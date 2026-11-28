"""Incoming ordinary deletion/prune preserve local trash, file owners and rollback."""

import sqlite3
from dataclasses import replace
from uuid import UUID, uuid4

import pytest
from test_sync_block_capture import event
from test_sync_category_capture import NOW, bound
from test_sync_inbound_store import incoming

from ritm.application.tasks import TaskService
from ritm.domain.completion import remove_node
from ritm.domain.tasks import ChecklistItem, Subtask, Task
from ritm.integrations.sync_codec import BlockRecord, RemovalRecord, TaskRecord
from ritm.storage import attachments
from ritm.storage.sqlite import TaskStore


def root_marker(task, *, revision=3, epoch=1):
    return RemovalRecord(
        entity_kind="task",
        entity_id=task.id,
        revision=revision,
        delete_epoch=epoch,
        reason="user_deleted",
    )


def attach(store, profile, task, node):
    path = profile / f"file-{uuid4()}.txt"
    path.write_text("Keep local contents", encoding="utf-8")
    return attachments.copy_attachment(store, profile, task.id, node.id, path)


def test_remote_root_delete_keeps_files_blocks_and_restorable_trash(tmp_path):
    path = tmp_path / "tasks.sqlite3"
    task = Task(title="Delete remotely", subtasks=(Subtask(title="Step"),))
    block = BlockRecord(block=event(task.id))
    with bound(path, snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task), block), bootstrap=True)
        file = attach(store, tmp_path, task, task.subtasks[0])
        block_mark = RemovalRecord(
            entity_kind="block",
            entity_id=block.block.id,
            revision=3,
            delete_epoch=1,
            reason="user_deleted",
        )
        candidate = incoming(store, root_marker(task), block_mark, revision=3)
        result = store.apply_sync_incoming(candidate)
        assert result.status == "applied"
        assert store.get_task(task.id) is None and not store.list_work_blocks()
        assert not store.list_attachments()
        assert len(store.list_trash()) == 1 and store.list_trash()[0]["kind"] == 0
        assert store._db.execute(
            "SELECT 1 FROM work_blocks WHERE id=?", (str(block.block.id),)
        ).fetchone()
        assert (
            attachments.saved_attachment_path(tmp_path, file).read_text() == "Keep local contents"
        )
        assert not store.list_sync_intents() and not store.list_sync_block_changes()
        assert store.apply_sync_incoming(candidate).status == "unchanged"
        assert len(store.list_trash()) == 1
    with TaskStore(path) as store:
        restored = TaskService(store).restore(UUID(store.list_trash()[0]["id"]))
        assert restored == task
        assert store.list_work_blocks() == (block.block,)
        assert store.list_attachments() == (file,)
        assert store.list_sync_intents()[-1].intent.action == "restore"


@pytest.mark.parametrize("level", [1, 2])
def test_remote_prune_archives_only_removed_branch_and_can_restore_it(tmp_path, level):
    task = Task(
        title="Root",
        subtasks=(
            Subtask(title="Remove", items=(ChecklistItem(title="Leaf"),)),
            Subtask(title="Keep"),
        ),
    )
    node = task.subtasks[0] if level == 1 else task.subtasks[0].items[0]
    changed = remove_node(task, node.id)
    changed = replace(changed, title="Remote title kept")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        file = attach(store, tmp_path, task, node)
        candidate = incoming(store, TaskRecord(task=changed), revision=3, epoch=1)
        result = store.apply_sync_incoming(candidate)
        assert result.status == "applied"
        assert store.get_task(task.id) == changed
        entry = store.list_trash()[0]
        assert entry["kind"] == level and entry["node_id"] == str(node.id)
        assert not store.list_attachments()
        assert attachments.saved_attachment_path(tmp_path, file).is_file()
        assert not store.list_sync_intents() and not store.list_sync_block_changes()
        assert store.apply_sync_incoming(candidate).status == "unchanged"
        assert len(store.list_trash()) == 1
        restored = TaskService(store).restore(UUID(entry["id"]))
        assert restored.title == "Remote title kept"
        assert store.list_attachments() == (file,)


@pytest.mark.parametrize("failure", ["trash", "root_delete", "baseline"])
def test_root_archive_failure_rolls_back_everything(tmp_path, failure):
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        task = Task(title="Root")
        first = incoming(store, TaskRecord(task=task))
        store.apply_sync_incoming(first, bootstrap=True)
        events = store._db.execute("SELECT count(*) FROM garden_events").fetchone()[0]
        table = {"trash": "trash", "root_delete": "nodes", "baseline": "sync_applied_snapshot"}[
            failure
        ]
        verb = "DELETE" if failure == "root_delete" else "INSERT"
        with store._db:
            store._db.execute(
                f"CREATE TRIGGER fail BEFORE {verb} ON {table} "
                "BEGIN SELECT RAISE(ABORT,'archive failure'); END"
            )
        with pytest.raises(sqlite3.IntegrityError, match="archive failure"):
            store.apply_sync_incoming(incoming(store, root_marker(task), revision=3))
        assert store.get_task(task.id) == task and not store.list_trash()
        assert store.read_sync_applied_snapshot() == first
        assert store.read_sync_snapshot() == first
        assert store.get_sync_task_presence(task.id) == "live"
        assert store._db.execute("SELECT count(*) FROM garden_events").fetchone()[0] == events
        assert not store.list_sync_intents()


def test_second_prune_failure_does_not_leave_first_branch_in_trash(tmp_path):
    task = Task(
        title="Root", subtasks=(Subtask(title="One"), Subtask(title="Two"), Subtask(title="Keep"))
    )
    changed = remove_node(remove_node(task, task.subtasks[0].id), task.subtasks[1].id)
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        first = incoming(store, TaskRecord(task=task))
        store.apply_sync_incoming(first, bootstrap=True)
        with store._db:
            store._db.execute(
                "CREATE TRIGGER fail BEFORE INSERT ON trash "
                f"WHEN NEW.node_id='{task.subtasks[1].id}' "
                "BEGIN SELECT RAISE(ABORT,'second branch failure'); END"
            )
        with pytest.raises(sqlite3.IntegrityError, match="second branch failure"):
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=changed), revision=3, epoch=1)
            )
        assert store.get_task(task.id) == task and not store.list_trash()
        assert store.read_sync_applied_snapshot() == first


def test_missing_linked_calendar_effect_is_not_accepted(tmp_path):
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        task = Task(title="Root")
        block = BlockRecord(block=event(task.id))
        first = incoming(store, TaskRecord(task=task), block)
        store.apply_sync_incoming(first, bootstrap=True)
        result = store.apply_sync_incoming(incoming(store, root_marker(task), revision=3))
        assert (
            result.status == "blocked"
            and "inbound_linked_calendar_effect_pending" in result.reasons
        )
        assert store.get_task(task.id) == task and not store.list_trash()
        assert store.read_sync_applied_snapshot() == first


def test_remote_restore_does_not_unhide_still_deleted_calendar(tmp_path):
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        task = Task(title="Root")
        block = BlockRecord(block=event(task.id))
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task), block), bootstrap=True)
        block_mark = RemovalRecord(
            entity_kind="block",
            entity_id=block.block.id,
            revision=3,
            delete_epoch=1,
            reason="user_deleted",
        )
        deleted = incoming(store, root_marker(task), block_mark, revision=3)
        assert store.apply_sync_incoming(deleted).status == "applied"
        partial = incoming(store, TaskRecord(task=task), block_mark, revision=4, epoch=2)
        result = store.apply_sync_incoming(partial)
        assert (
            result.status == "blocked"
            and "inbound_linked_calendar_restore_pending" in result.reasons
        )
        assert store.get_task(task.id) is None and not store.list_work_blocks()
        complete = incoming(store, TaskRecord(task=task), block, revision=5, epoch=2)
        assert store.apply_sync_incoming(complete).status == "applied"
        assert store.get_task(task.id) == task and store.list_work_blocks() == (block.block,)
        assert len(store.list_trash()) == 1  # Old local history was not erased by remote restore.


def test_intermediate_prune_completion_does_not_award_garden(tmp_path):
    from ritm.application.garden_runtime import sync_garden
    from ritm.domain.completion import add_subtask

    task = Task(
        title="Root", subtasks=(Subtask(title="Done", completed=True), Subtask(title="Remove"))
    )
    changed = add_subtask(remove_node(task, task.subtasks[1].id), Subtask(title="New unfinished"))
    assert not changed.completed
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        sync_garden(store, tmp_path, NOW, zone="UTC", enabled=True)
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        assert sync_garden(store, tmp_path, NOW, zone="UTC")["balance"] == "100.00"
        assert (
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=changed), revision=3, epoch=1)
            ).status
            == "applied"
        )
        view = sync_garden(store, tmp_path, NOW, zone="UTC")
        assert view["balance"] == "100.00" and view["roots"] == 0 and not view["firstTask"]
        assert not store.get_task(task.id).completed
        assert task.id not in store.list_completion_dates()


def test_prune_barrier_includes_confirmed_own_effect_not_only_applied_baseline(tmp_path):
    from test_sync_prepare_loop import confirmed

    task = Task(title="Root", subtasks=(Subtask(title="A"), Subtask(title="B"), Subtask(title="C")))
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        first = incoming(store, TaskRecord(task=task))
        store.apply_sync_incoming(first, bootstrap=True)
        TaskService(store).delete_node(task.id, task.subtasks[0].id, NOW)
        step = store.prepare_next_sync(NOW)
        assert step.request.operation.action == "prune"
        receipt, snapshot = confirmed(store.read_sync_snapshot(), step.request, None)
        store.save_sync_receipt_and_snapshot(receipt, snapshot)
        assert receipt.delete_epoch == 1
        changed = remove_node(store.get_task(task.id), task.subtasks[1].id)
        invalid = incoming(store, TaskRecord(task=changed), revision=receipt.revision + 1, epoch=1)
        result = store.apply_sync_incoming(invalid)
        assert result.status == "blocked" and "inbound_prune_requires_epoch" in result.reasons
        assert len(store.list_trash()) == 1
        valid = incoming(store, TaskRecord(task=changed), revision=receipt.revision + 1, epoch=2)
        assert store.apply_sync_incoming(valid).status == "applied"
        assert len(store.list_trash()) == 2 and store.get_task(task.id) == changed
        assert store.get_frozen_sync_request(step.request.intent_id).raw == step.request.raw


def test_mapped_root_delete_and_remote_restore_preserve_original_file_owner(tmp_path):
    task = Task(title="Local root", subtasks=(Subtask(title="Local node"),))
    remote = replace(task, id=uuid4(), subtasks=(replace(task.subtasks[0], id=uuid4()),))
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task)
        with store._db:
            for a, b in ((task.id, remote.id), (task.subtasks[0].id, remote.subtasks[0].id)):
                store._db.execute("INSERT INTO sync_identities VALUES (?,?,1)", (str(a), str(b)))
        store.apply_sync_incoming(incoming(store, TaskRecord(task=remote)), bootstrap=True)
        file = attach(store, tmp_path, task, task.subtasks[0])
        assert (
            store.apply_sync_incoming(incoming(store, root_marker(remote), revision=3)).status
            == "applied"
        )
        assert store.get_task(task.id) is None and store.get_task(remote.id) is None
        assert store.list_trash()[0]["task_id"] == str(task.id)
        assert attachments.saved_attachment_path(tmp_path, file).is_file()
        assert (
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=remote), revision=4, epoch=2)
            ).status
            == "applied"
        )
        assert store.get_task(task.id) == task and store.get_task(remote.id) is None
        assert store.list_attachments() == (file,)
        assert not store.list_sync_intents() and not store.list_sync_block_changes()


def test_new_live_block_cannot_be_attached_to_a_root_being_deleted(tmp_path):
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        task = Task(title="Root")
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        bad = BlockRecord(block=event(task.id), archived_task_title=task.title)
        result = store.apply_sync_incoming(incoming(store, root_marker(task), bad, revision=3))
        assert (
            result.status == "blocked"
            and "inbound_linked_calendar_effect_pending" in result.reasons
        )
        assert store.get_task(task.id) == task and not store.list_trash()
        assert not store.list_work_blocks()


def test_deleted_child_cannot_return_without_a_new_root_generation(tmp_path):
    task = Task(title="Root", subtasks=(Subtask(title="Restore later"), Subtask(title="Keep")))
    changed = remove_node(task, task.subtasks[0].id)
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        node_mark = RemovalRecord(
            entity_kind="node",
            entity_id=task.subtasks[0].id,
            root_id=task.id,
            revision=3,
            delete_epoch=1,
            reason="user_deleted",
        )
        pruned = incoming(store, TaskRecord(task=changed), node_mark, revision=3, epoch=1)
        assert store.apply_sync_incoming(pruned).status == "applied"
        stale = incoming(store, TaskRecord(task=task), revision=4, epoch=1)
        result = store.apply_sync_incoming(stale)
        assert result.status == "blocked" and "inbound_restore_requires_epoch" in result.reasons
        assert store.get_task(task.id) == changed
        restored = incoming(store, TaskRecord(task=task), revision=4, epoch=2)
        assert store.apply_sync_incoming(restored).status == "applied"
        assert store.get_task(task.id) == task and len(store.list_trash()) == 1
        assert not store.list_sync_intents()
