"""Block-three acceptance on disposable profiles and synthetic cloud snapshots."""

import sqlite3
from dataclasses import replace
from datetime import timedelta
from uuid import uuid4

import pytest
from test_sync_block_capture import event
from test_sync_category_capture import NOW, bound
from test_sync_inbound_store import incoming

from ritm.application.garden_events import GardenEventService
from ritm.application.tasks import TaskService
from ritm.domain.tasks import Category, Task
from ritm.integrations.sync_codec import (
    BlockRecord,
    CategoryRecord,
    OccurrenceRecord,
    RegularRecord,
    RemovalRecord,
    TaskRecord,
    history_id,
)
from ritm.storage.garden import GardenStore
from ritm.storage.sqlite import TaskStore

DAY = NOW.date()


def regular(task=None, **kwargs):
    return RegularRecord(
        id=uuid4(),
        first_day=DAY,
        interval_days=1,
        current_day=DAY,
        current=TaskRecord(task=task or Task(title="Repeat")),
        **kwargs,
    )


def mark(kind, identifier, revision=3, epoch=1, root=None, reason="user_deleted"):
    return RemovalRecord(
        entity_kind=kind,
        entity_id=identifier,
        revision=revision,
        delete_epoch=epoch,
        reason=reason,
        root_id=root,
    )


def test_calendar_delete_restore_and_restart(tmp_path):
    path = tmp_path / "tasks.sqlite3"
    block = BlockRecord(block=event())
    with bound(path, snapshot=True) as store:
        assert store.apply_sync_incoming(incoming(store, block), bootstrap=True).status == "applied"
        deleted = incoming(store, mark("block", block.block.id), revision=3)
        assert store.apply_sync_incoming(deleted).status == "applied"
        assert store.list_archived_work_blocks() == (block.block,)
        assert store.get_work_block(block.block.id) is None
        assert store.apply_sync_incoming(deleted).status == "unchanged"
        assert not store.list_sync_block_changes()
    with TaskStore(path) as store:
        moved = replace(block, block=replace(block.block, title="Restored"))
        restored = incoming(store, moved, revision=4, epoch=2)
        assert store.apply_sync_incoming(restored).status == "applied"
        assert store.get_work_block(block.block.id) == moved.block
        assert not store.list_archived_work_blocks()


def test_regular_rollover_keeps_completed_history(tmp_path):
    first = regular()
    completed = replace(
        first,
        current=TaskRecord(task=replace(first.current.task, completed=True), completed_at=NOW),
    )
    next_root = Task(title="Next")
    later = replace(first, current_day=DAY + timedelta(days=1), current=TaskRecord(task=next_root))
    history = OccurrenceRecord(
        id=history_id(first.id, DAY), rule_id=first.id, day=DAY, current=completed.current
    )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        assert store.apply_sync_incoming(incoming(store, first), bootstrap=True).status == "applied"
        assert store.apply_sync_incoming(incoming(store, completed, revision=3)).status == "applied"
        result = store.apply_sync_incoming(incoming(store, history, later, revision=4, epoch=1))
        assert result.status == "applied", result
        assert store.get_task(first.current.task.id) == completed.current.task
        assert store.list_recurrences()[0]["task_id"] == str(next_root.id)
        assert store._regular_source_record(store.get_task(first.current.task.id)) == history
        assert not store.list_sync_regular_changes()
        assert (
            store.apply_sync_incoming(incoming(store, history, later, revision=4, epoch=1)).status
            == "unchanged"
        )


def test_skipped_regular_root_remains_physical_and_stops_without_trash(tmp_path):
    first = regular()
    later = replace(
        first, current_day=DAY + timedelta(days=1), current=TaskRecord(task=Task(title="Next"))
    )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, first), bootstrap=True)
        assert (
            store.apply_sync_incoming(incoming(store, later, revision=3, epoch=1)).status
            == "applied"
        )
        assert store.get_task(first.current.task.id) is not None
        assert store.is_skipped_occurrence(first.current.task.id)
        closed = mark("regular", later.id, revision=4, epoch=2)
        assert store.apply_sync_incoming(incoming(store, closed, revision=4)).status == "applied"
        assert not store.list_recurrences() and not store.list_trash()
        assert store.get_task(later.current.task.id) is not None


def test_stop_role_transition_preserves_task_and_pending_edits_defer(tmp_path):
    first = regular()
    plain = replace(first.current, task=replace(first.current.task, title="Stopped"))
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, first), bootstrap=True)
        closed = mark("regular", first.id, revision=3, epoch=1)
        candidate = incoming(store, closed, plain, revision=3, epoch=1)
        assert store.apply_sync_incoming(candidate).status == "applied"
        assert store.get_task(plain.task.id) == plain.task
        assert not store.list_recurrences()
        TaskService(store).rename_node(plain.task.id, plain.task.id, "Local")
        updated = incoming(
            store,
            closed,
            replace(plain, task=replace(plain.task, title="Remote")),
            revision=4,
            epoch=1,
        )
        assert store.apply_sync_incoming(updated).status == "blocked"
        assert store.get_task(plain.task.id).title == "Local"


def test_new_remote_completion_is_rewarded_once_after_bootstrap_and_reopen(tmp_path):
    path = tmp_path / "tasks.sqlite3"
    task = Task(title="Work")
    with (
        bound(path, snapshot=True) as store,
        GardenStore(tmp_path / "garden.sqlite3", month="2026-11") as garden,
    ):
        service = GardenEventService(store, garden, award_achievements=True)
        service.begin(NOW)
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        service.drain()
        initial = garden.snapshot().balance
        completed = TaskRecord(task=replace(task, completed=True), completed_at=NOW)
        snapshot = incoming(store, completed, revision=3)
        assert store.apply_sync_incoming(snapshot).status == "applied"
        service.drain()
        balance = garden.snapshot().balance
        assert balance > initial
        assert store.apply_sync_incoming(snapshot).status == "unchanged"
        assert service.drain() == 0 and garden.snapshot().balance == balance
        assert (
            store.apply_sync_incoming(incoming(store, TaskRecord(task=task), revision=4)).status
            == "applied"
        )
        service.drain()
        assert store.apply_sync_incoming(incoming(store, completed, revision=5)).status == "applied"
        service.drain()
        assert garden.snapshot().balance == balance
        assert len(garden.achievement_snapshot().roots) == 1


@pytest.mark.parametrize("choice", ["local", "remote"])
def test_initial_merge_explicit_choice_has_outbox_or_remote_write(tmp_path, choice):
    task = Task(title="Local")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task)
        remote = TaskRecord(task=replace(task, title="Remote"))
        snapshot = incoming(store, remote)
        preview = store.preview_sync_merge(snapshot)
        assert preview.plan.needs_resolution
        result = store.apply_sync_incoming(
            snapshot, bootstrap=True, choices={("task", task.id): choice}, merge_token=preview.token
        )
        assert result.status == "applied"
        assert store.get_task(task.id).title == ("Local" if choice == "local" else "Remote")
        queued = store.list_sync_intents()
        assert len(queued) == (1 if choice == "local" else 0)
        if queued:
            assert store.prepare_next_sync(NOW).status == "prepared"


def test_review_token_rejects_new_edit_and_pending_cannot_be_overridden(tmp_path):
    task = Task(title="Local")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task)
        snapshot = incoming(store, TaskRecord(task=replace(task, title="Remote")))
        preview = store.preview_sync_merge(snapshot)
        TaskService(store).rename_node(task.id, task.id, "New local")
        with pytest.raises(ValueError, match="предпросмотр"):
            store.apply_sync_incoming(
                snapshot,
                bootstrap=True,
                choices={("task", task.id): "remote"},
                merge_token=preview.token,
            )
        new = store.preview_sync_merge(snapshot)
        with pytest.raises(ValueError, match="UUID"):
            store.apply_sync_incoming(
                snapshot,
                bootstrap=True,
                choices={("task", task.id): "remote"},
                merge_token=new.token,
            )
        assert store.get_task(task.id).title == "New local"


@pytest.mark.parametrize(
    "table", ["completion_claims", "work_block_archive", "sync_applied_snapshot"]
)
def test_lifecycle_sql_failure_rolls_back_everything(tmp_path, table):
    task = Task(title="Root")
    block = BlockRecord(block=event())
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        first = incoming(store, TaskRecord(task=task), block)
        store.apply_sync_incoming(first, bootstrap=True)
        store.begin_garden_source(NOW)
        count = len(store.garden_events_after()[1])
        store._db.execute(
            f"CREATE TEMP TRIGGER fail_step BEFORE INSERT ON {table} "
            "BEGIN SELECT RAISE(ABORT,'fault'); END"
        )
        candidate = incoming(
            store,
            TaskRecord(task=replace(task, completed=True), completed_at=NOW),
            mark("block", block.block.id),
            revision=3,
        )
        with pytest.raises(sqlite3.IntegrityError):
            store.apply_sync_incoming(candidate)
        assert store.get_task(task.id) == task
        assert store.get_work_block(block.block.id) == block.block
        assert store.read_sync_applied_snapshot() == first
        assert store.read_sync_snapshot() == first
        assert len(store.garden_events_after()[1]) == count


def test_category_deletion_and_orphan_caption_are_not_fake_tasks(tmp_path):
    category = Category(title="Subject")
    root = Task(title="Root", category_id=category.id)
    block = BlockRecord(block=event(uuid4()), archived_task_title="Old task")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(
            incoming(store, CategoryRecord(category=category), TaskRecord(task=root)),
            bootstrap=True,
        )
        candidate = incoming(
            store,
            mark("category", category.id),
            TaskRecord(task=replace(root, category_id=None)),
            block,
            revision=3,
        )
        assert store.apply_sync_incoming(candidate).status == "applied"
        assert not store.list_categories()
        assert store.get_task(block.block.task_id) is None
        assert store.list_orphan_calendar_titles() == {block.block.id: "Old task"}
        from ritm.ui.calendar import calendar_view

        view = calendar_view(
            store.list_tasks(),
            store.list_work_blocks(),
            mode="week",
            anchor=DAY,
            selected=DAY,
            today=DAY,
            archived_titles=store.list_orphan_calendar_titles(),
        )
        assert any(
            e["kind"] == "archived_block" and e["title"] == "Old task"
            for e in view["selectedEvents"]
        )


def test_bootstrap_old_completion_never_reawards_after_remote_reopen(tmp_path):
    task = Task(title="Already done", completed=True)
    with (
        bound(tmp_path / "tasks.sqlite3", snapshot=True) as store,
        GardenStore(tmp_path / "garden.sqlite3", month="2026-11") as garden,
    ):
        service = GardenEventService(store, garden, award_achievements=True)
        service.begin(NOW)
        store.apply_sync_incoming(
            incoming(store, TaskRecord(task=task, completed_at=NOW)), bootstrap=True
        )
        service.drain()
        balance = garden.snapshot().balance
        opened = TaskRecord(task=replace(task, completed=False))
        store.apply_sync_incoming(incoming(store, opened, revision=3))
        store.apply_sync_incoming(
            incoming(store, TaskRecord(task=task, completed_at=NOW), revision=4)
        )
        service.drain()
        assert garden.snapshot().balance == balance
        assert not garden.achievement_snapshot().roots


def test_partial_completion_then_root_and_prune_does_not_claim_phantom_root(tmp_path):
    from ritm.domain.completion import set_completed
    from ritm.domain.tasks import Subtask

    task = Task(title="Tree", subtasks=(Subtask(title="A"), Subtask(title="B")))
    partial = set_completed(task, task.subtasks[0].id, True)
    done = set_completed(partial, task.id, True)
    with (
        bound(tmp_path / "tasks.sqlite3", snapshot=True) as store,
        GardenStore(tmp_path / "garden.sqlite3", month="2026-11") as garden,
    ):
        service = GardenEventService(store, garden, award_achievements=True)
        service.begin(NOW)
        store.apply_sync_incoming(incoming(store, TaskRecord(task=partial)), bootstrap=True)
        pruned = replace(
            partial, title="Changed", subtasks=(partial.subtasks[0], Subtask(title="C"))
        )
        assert (
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=pruned), revision=3, epoch=1)
            ).status
            == "applied"
        )
        assert (
            store._db.execute(
                "SELECT 1 FROM completion_claims WHERE node_id=?", (str(task.id),)
            ).fetchone()
            is None
        )
        done = set_completed(pruned, pruned.id, True)
        assert (
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=done, completed_at=NOW), revision=4, epoch=1)
            ).status
            == "applied"
        )
        service.drain()
        assert garden.achievement_snapshot().roots == (str(task.id),)


def test_deleted_calendar_marker_survives_omission_and_rejects_stale_restore(tmp_path):
    block = BlockRecord(block=event())
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, block), bootstrap=True)
        store.apply_sync_incoming(incoming(store, mark("block", block.block.id), revision=3))
        store.apply_sync_incoming(incoming(store, revision=4))
        with pytest.raises(ValueError, match="поколения"):
            store.apply_sync_incoming(incoming(store, block, revision=5, epoch=1))
        assert not store.list_work_blocks()
        # Once an omitted tombstone is supplied again it can be restored explicitly.
        deleted = incoming(store, mark("block", block.block.id, revision=5), revision=5)
        assert store.apply_sync_incoming(deleted).status == "applied"
        assert (
            store.apply_sync_incoming(incoming(store, block, revision=6, epoch=2)).status
            == "applied"
        )


def test_orphan_parent_arriving_later_is_linked_without_duplicate_identity(tmp_path):
    task = Task(title="Returned parent")
    block = BlockRecord(block=event(task.id), archived_task_title="Old caption")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, block), bootstrap=True)
        linked = replace(block, archived_task_title=None)
        assert (
            store.apply_sync_incoming(
                incoming(store, TaskRecord(task=task), linked, revision=3)
            ).status
            == "applied"
        )
        assert store.get_work_block(block.block.id).task_id == task.id
        assert not store.list_orphan_calendar_titles()


def test_history_retention_and_deletion_keep_local_tree_then_trash(tmp_path):
    root = Task(title="History", completed=True)
    rule = uuid4()
    history = OccurrenceRecord(
        id=history_id(rule, DAY),
        rule_id=rule,
        day=DAY,
        current=TaskRecord(task=root, completed_at=NOW),
    )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, history), bootstrap=True)
        retained = mark("occurrence", history.id, root=root.id, reason="retention")
        assert store.apply_sync_incoming(incoming(store, retained, revision=3)).status == "applied"
        assert store.get_task(root.id) == root
        # Retention is not deletion; a subsequent explicit delete archives local history.
        deleted = mark("occurrence", history.id, root=root.id, revision=4, epoch=2)
        assert store.apply_sync_incoming(incoming(store, deleted, revision=4)).status == "applied"
        assert store.get_task(root.id) is None
        assert len(store.list_trash()) == 1


def test_initial_service_creates_verified_backup_and_rejects_changed_copy(tmp_path):
    from ritm.application.sync_merge import InitialMergeService

    profile = tmp_path / "profile"
    profile.mkdir()
    with bound(profile / "tasks.sqlite3", snapshot=True) as store:
        candidate = incoming(store, TaskRecord(task=Task(title="Remote")))
        service = InitialMergeService(store, profile)
        review = service.review(candidate, tmp_path / "copies", NOW)
        assert review.backup.is_file()
        review.backup.write_bytes(b"changed copy")
        with pytest.raises(ValueError, match="копия"):
            service.apply(review, {})
        assert not store.list_tasks()
        review = service.review(candidate, tmp_path / "copies", NOW)
        assert service.apply(review, {}).status == "applied"


def test_initial_service_detects_edit_during_backup(tmp_path, monkeypatch):
    from ritm.application import sync_merge

    profile = tmp_path / "profile"
    profile.mkdir()
    with bound(profile / "tasks.sqlite3", snapshot=True) as store:
        service = sync_merge.InitialMergeService(store, profile)
        original = sync_merge.create_backup

        def concurrent(*args, **kwargs):
            archive = original(*args, **kwargs)
            with TaskStore(profile / "tasks.sqlite3") as other:
                other.create_task(Task(title="Concurrent local task"))
            return archive

        monkeypatch.setattr(sync_merge, "create_backup", concurrent)
        with pytest.raises(ValueError, match="изменились"):
            service.review(incoming(store), tmp_path / "copies", NOW)
        assert store.read_sync_applied_snapshot() is None


@pytest.mark.parametrize("kind", ["ordinary", "regular", "history"])
def test_dirty_editor_protects_every_root_role(tmp_path, kind):
    record = TaskRecord(task=Task(title="Root"))
    if kind == "regular":
        record = regular(record.task)
    if kind == "history":
        rule = uuid4()
        record = OccurrenceRecord(
            id=history_id(rule, DAY),
            rule_id=rule,
            day=DAY,
            current=TaskRecord(task=replace(record.task, completed=True), completed_at=NOW),
        )
    root = record.task if kind == "ordinary" else record.current.task
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, record), bootstrap=True)
        payload = (
            replace(record, task=replace(root, title="Remote"))
            if kind == "ordinary"
            else replace(
                record, current=replace(record.current, task=replace(root, title="Remote"))
            )
        )
        result = store.apply_sync_incoming(
            incoming(store, payload, revision=3), protected_inputs=frozenset({("node", root.id)})
        )
        assert result.status == "blocked"
        assert store.get_task(root.id) == root


@pytest.mark.parametrize(
    "table",
    ["recurrence_rules", "recurrence_occurrences", "calendar_orphans", "sync_inbound_versions"],
)
def test_role_and_caption_sql_failure_leave_no_partial_bootstrap(tmp_path, table):
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        record = regular()
        block = BlockRecord(block=event(uuid4()), archived_task_title="Archived")
        store._db.execute(
            f"CREATE TEMP TRIGGER fail_role BEFORE INSERT ON {table} "
            "BEGIN SELECT RAISE(ABORT,'fault'); END"
        )
        with pytest.raises(sqlite3.IntegrityError):
            store.apply_sync_incoming(incoming(store, record, block), bootstrap=True)
        assert not store.list_tasks() and not store.list_work_blocks()
        assert not store.list_recurrences() and not store.list_orphan_calendar_titles()
        assert store.read_sync_applied_snapshot() is None


def test_fresh_edit_after_incoming_epoch_uses_new_base_without_rebasing_old_request(tmp_path):
    from test_sync_prepare_loop import confirmed

    task = Task(title="Original")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        TaskService(store).rename_node(task.id, task.id, "Own edit")
        prepared = store.prepare_next_sync(NOW)
        receipt, frame = confirmed(store.read_sync_snapshot(), prepared.request, None)
        store.save_sync_receipt_and_snapshot(receipt, frame)
        foreign = TaskRecord(task=replace(task, title="Foreign prune"))
        candidate = incoming(store, foreign, revision=4, epoch=1)
        assert store.apply_sync_incoming(candidate).status == "applied"
        assert store._frozen_sync_request(prepared.request.intent_id).raw == prepared.request.raw
        TaskService(store).rename_node(task.id, task.id, "Edit after import")
        next_step = store.prepare_next_sync(NOW)
        assert next_step.status == "prepared", next_step
        assert next_step.request.operation.delete_epoch == 1
        assert next_step.request.operation.base_revision == 4
        assert store._frozen_sync_request(prepared.request.intent_id).raw == prepared.request.raw


@pytest.mark.parametrize("role", ["regular", "history"])
@pytest.mark.parametrize("choice", ["local", "remote"])
def test_initial_same_role_choice_preserves_lifecycle_and_queues_local(tmp_path, role, choice):
    record = regular()
    if role == "history":
        record = OccurrenceRecord(
            id=history_id(record.id, DAY),
            rule_id=record.id,
            day=DAY,
            current=TaskRecord(task=replace(record.current.task, completed=True), completed_at=NOW),
        )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, record), bootstrap=True)
        # Simulate existing local divergence without creating a pending outbound edit.
        with store.suppress_sync_capture("bootstrap"):
            TaskService(store).rename_node(record.current.task.id, record.current.task.id, "Local")
        remote = replace(
            record,
            current=replace(record.current, task=replace(record.current.task, title="Remote")),
        )
        frame = incoming(store, remote, revision=3)
        preview = store.preview_sync_merge(frame)
        kind = "regular" if role == "regular" else "occurrence"
        assert (
            store.apply_sync_incoming(
                frame, choices={(kind, record.id): choice}, merge_token=preview.token
            ).status
            == "applied"
        )
        assert store.get_task(record.current.task.id).title == (
            "Local" if choice == "local" else "Remote"
        )
        if choice == "local":
            assert store.list_sync_regular_changes()
            assert store.prepare_next_sync(NOW).status == "prepared"
        else:
            assert not store.list_sync_regular_changes()


def test_local_choice_keeps_future_edits_as_put_instead_of_duplicate_create(tmp_path):
    task = Task(title="Local")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task)
        frame = incoming(store, TaskRecord(task=replace(task, title="Remote")))
        preview = store.preview_sync_merge(frame)
        store.apply_sync_incoming(
            frame, bootstrap=True, choices={("task", task.id): "local"}, merge_token=preview.token
        )
        TaskService(store).rename_node(task.id, task.id, "New local")
        assert [q.intent.action for q in store.list_sync_intents()] == ["put", "put"]


def test_absent_completion_timestamp_stays_absent_in_local_canonical_record(tmp_path):
    task = Task(title="Root")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        completed = TaskRecord(task=replace(task, completed=True))
        assert store.apply_sync_incoming(incoming(store, completed, revision=3)).status == "applied"
        assert store._sync_task_record(store.get_task(task.id)) == completed
        changed = replace(completed, task=replace(completed.task, title="Renamed remotely"))
        assert store.apply_sync_incoming(incoming(store, changed, revision=4)).status == "applied"


def test_local_task_choice_restores_required_category_before_task(tmp_path):
    category = Category(title="Local category")
    task = Task(title="Original", category_id=category.id)
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(
            incoming(store, CategoryRecord(category=category), TaskRecord(task=task)),
            bootstrap=True,
        )
        with store.suppress_sync_capture("bootstrap"):
            TaskService(store).rename_node(task.id, task.id, "Local")
        candidate = incoming(
            store,
            mark("category", category.id),
            TaskRecord(task=replace(task, title="Remote", category_id=None)),
            revision=3,
        )
        preview = store.preview_sync_merge(candidate)
        result = store.apply_sync_incoming(
            candidate, choices={("task", task.id): "local"}, merge_token=preview.token
        )
        assert result.status == "applied"
        assert store.get_task(task.id).category_id == category.id
        queue = store.list_sync_intents()
        assert [(q.intent.target_kind, q.intent.action) for q in queue] == [
            ("category", "restore"),
            ("task", "put"),
        ]
        assert store.prepare_next_sync(NOW).status == "prepared"


def test_history_identity_cannot_switch_to_another_root(tmp_path):
    rule = uuid4()
    root = Task(title="History", completed=True)
    history = OccurrenceRecord(
        id=history_id(rule, DAY), rule_id=rule, day=DAY, current=TaskRecord(task=root)
    )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, history), bootstrap=True)
        changed = replace(history, current=TaskRecord(task=Task(title="Foreign", completed=True)))
        result = store.apply_sync_incoming(incoming(store, changed, revision=3))
        assert result.status == "blocked" and "history_parent_changed" in result.reasons
        assert store.get_task(root.id) == root


def test_migration_v24_seeds_old_claims_and_backup_preserves_only_user_state(tmp_path):
    from zipfile import ZipFile

    from migration_support import drop_later_task_tables

    from ritm.storage.backup import create_backup, inspect_backup

    profile = tmp_path / "profile"
    profile.mkdir()
    path = profile / "tasks.sqlite3"
    task = Task(title="Old done", completed=True)
    with bound(path, snapshot=True) as store:
        first = incoming(store, TaskRecord(task=task, completed_at=NOW))
        store.apply_sync_incoming(first, bootstrap=True)
    with sqlite3.connect(path) as db:
        drop_later_task_tables(db, 24)
        db.execute("PRAGMA user_version=24")
    with TaskStore(path) as store:
        assert store._db.execute("SELECT node_id FROM completion_claims").fetchone()[0] == str(
            task.id
        )
        assert store._db.execute("SELECT 1 FROM sync_inbound_versions").fetchone()
        orphan = BlockRecord(block=event(uuid4()), archived_task_title="Archive caption")
        store.apply_sync_incoming(
            incoming(store, TaskRecord(task=task, completed_at=NOW), orphan, revision=3)
        )
        TaskService(store).rename_node(task.id, task.id, "Local rename")
        assert store._db.execute("SELECT 1 FROM sync_capture_bases").fetchone()
    archive = create_backup(profile, tmp_path / "copies", NOW)
    inspect_backup(archive)
    copied = tmp_path / "copy.sqlite3"
    with ZipFile(archive) as zipped:
        copied.write_bytes(zipped.read("tasks.sqlite3"))
    with TaskStore(copied) as store:
        assert store._db.execute("SELECT node_id FROM completion_claims").fetchone()[0] == str(
            task.id
        )
        assert store.list_orphan_calendar_titles() == {orphan.block.id: "Archive caption"}
        assert not store._db.execute("SELECT 1 FROM sync_inbound_versions").fetchone()
        assert not store._db.execute("SELECT 1 FROM sync_capture_bases").fetchone()
        assert store.get_sync_binding() is None
    with TaskStore(path) as store:
        assert store._db.execute("SELECT 1 FROM sync_inbound_versions").fetchone()
        assert store._db.execute("SELECT 1 FROM sync_capture_bases").fetchone()


def test_local_regular_choice_does_not_close_local_rule_when_remote_deleted(tmp_path):
    record = regular()
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, record), bootstrap=True)
        with store.suppress_sync_capture("bootstrap"):
            TaskService(store).rename_node(record.current.task.id, record.current.task.id, "Local")
        frame = incoming(store, mark("regular", record.id), revision=3)
        preview = store.preview_sync_merge(frame)
        result = store.apply_sync_incoming(
            frame, choices={("regular", record.id): "local"}, merge_token=preview.token
        )
        assert result.status == "applied"
        assert store.list_recurrences()[0]["id"] == str(record.id)
        assert store.list_sync_intents()[-1].intent.action == "restore"
        assert store.prepare_next_sync(NOW).status == "prepared"


def test_orphan_is_in_local_projection_and_cannot_be_dragged(tmp_path):
    from ritm.integrations.sync_projection import project_local
    from ritm.ui.calendar import calendar_view

    block = BlockRecord(block=event(uuid4()), archived_task_title="Archived parent")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        frame = incoming(store, block)
        store.apply_sync_incoming(frame, bootstrap=True)
        settings = frame.entries[0].entity
        source = store.read_sync_source(settings)
        assert block.block.task_id not in source.deleted_ids
        projected = project_local(source, NOW)
        assert any(e == block for e in projected.entities)
        view = calendar_view(
            store.list_tasks(),
            store.list_work_blocks(),
            mode="week",
            anchor=DAY,
            selected=DAY,
            today=DAY,
            archived_titles=store.list_orphan_calendar_titles(),
        )
        assert len(view["timeline"]) == 1
        assert not view["timeline"][0]["canMove"] and not view["timeline"][0]["canResize"]


def test_category_used_in_local_trash_is_preserved_on_cloud_delete(tmp_path):
    category = Category(title="Old category")
    task = Task(title="Old task", category_id=category.id)
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task, category)
            trash = TaskService(store).delete_node(task.id, task.id)
        first = incoming(store, CategoryRecord(category=category))
        assert store.apply_sync_incoming(first, bootstrap=True).status == "applied"
        deleted = incoming(store, mark("category", category.id), revision=3)
        assert store.apply_sync_incoming(deleted).status == "applied"
        assert store.list_categories() == (category,)
        from uuid import UUID

        assert TaskService(store).restore(UUID(trash)).category_id == category.id


def test_review_can_resolve_local_divergence_at_same_applied_revision(tmp_path):
    task = Task(title="Remote")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        frame = incoming(store, TaskRecord(task=task))
        store.apply_sync_incoming(frame, bootstrap=True)
        with store.suppress_sync_capture("bootstrap"):
            TaskService(store).rename_node(task.id, task.id, "Unqueued local divergence")
        preview = store.preview_sync_merge(frame)
        result = store.apply_sync_incoming(
            frame, choices={("task", task.id): "remote"}, merge_token=preview.token
        )
        assert result.status == "applied"
        assert store.get_task(task.id) == task


def test_calendar_and_root_can_restore_after_tombstones_leave_latest_frame(tmp_path):
    task = Task(title="Root")
    block = BlockRecord(block=event(task.id))
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task), block), bootstrap=True)
        frame = incoming(store, mark("task", task.id), mark("block", block.block.id), revision=3)
        store.apply_sync_incoming(frame)
        store.apply_sync_incoming(incoming(store, revision=4))
        result = store.apply_sync_incoming(
            incoming(store, TaskRecord(task=task), block, revision=5, epoch=2)
        )
        assert result.status == "applied"
        assert (
            store.get_task(task.id) == task and store.get_work_block(block.block.id) == block.block
        )


def test_history_parent_conflict_cannot_be_overridden_with_review_choice(tmp_path):
    rule = uuid4()
    history = OccurrenceRecord(
        id=history_id(rule, DAY),
        rule_id=rule,
        day=DAY,
        current=TaskRecord(task=Task(title="Original", completed=True)),
    )
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, history), bootstrap=True)
        changed = replace(history, current=TaskRecord(task=Task(title="Foreign", completed=True)))
        candidate = incoming(store, changed, revision=3)
        preview = store.preview_sync_merge(candidate)
        with pytest.raises(ValueError, match="UUID"):
            store.apply_sync_incoming(
                candidate, choices={("occurrence", history.id): "remote"}, merge_token=preview.token
            )
        assert store.get_task(history.current.task.id) == history.current.task


@pytest.mark.parametrize("new", [False, True])
def test_late_first_sight_of_completed_history_only_rewards_proven_new_work(tmp_path, new):
    with (
        bound(tmp_path / "tasks.sqlite3", snapshot=True) as store,
        GardenStore(tmp_path / "garden.sqlite3", month="2026-11") as garden,
    ):
        service = GardenEventService(store, garden, award_achievements=True)
        service.begin(NOW)
        store.apply_sync_incoming(incoming(store), bootstrap=True)
        service.drain()
        initial = garden.snapshot().balance
        task = Task(title="Later first sight", completed=True)
        timestamp = NOW + timedelta(hours=1) if new else NOW - timedelta(days=1)
        record = TaskRecord(task=task, completed_at=timestamp)
        assert store.apply_sync_incoming(incoming(store, record, revision=3)).status == "applied"
        service.drain()
        assert (garden.snapshot().balance > initial) is new
        assert (str(task.id) in garden.achievement_snapshot().roots) is new


def test_initial_remote_tree_choice_archives_unsynced_local_branch_with_files(tmp_path):
    from test_sync_incoming_trash import attach

    from ritm.domain.tasks import Subtask
    from ritm.storage.attachments import saved_attachment_path

    task = Task(title="Local tree", subtasks=(Subtask(title="Only local"),))
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        with store.suppress_sync_capture("bootstrap"):
            store.create_task(task)
        file = attach(store, tmp_path, task, task.subtasks[0])
        remote = TaskRecord(task=replace(task, title="Remote tree", subtasks=()))
        frame = incoming(store, remote)
        preview = store.preview_sync_merge(frame)
        assert (
            store.apply_sync_incoming(
                frame,
                bootstrap=True,
                choices={("task", task.id): "remote"},
                merge_token=preview.token,
            ).status
            == "applied"
        )
        assert store.get_task(task.id) == remote.task
        assert store.list_trash()[0]["node_id"] == str(task.subtasks[0].id)
        assert saved_attachment_path(tmp_path, file).is_file()
        assert not store.list_sync_intents()


def test_first_unsent_edit_cannot_rebase_to_unapplied_foreign_epoch(tmp_path):
    task = Task(title="Imported")
    with bound(tmp_path / "tasks.sqlite3", snapshot=True) as store:
        store.apply_sync_incoming(incoming(store, TaskRecord(task=task)), bootstrap=True)
        TaskService(store).rename_node(task.id, task.id, "Unsent local edit")
        foreign = incoming(
            store, TaskRecord(task=replace(task, title="Foreign generation")), revision=3, epoch=1
        )
        store.remember_sync_snapshot(foreign)
        step = store.prepare_next_sync(NOW)
        assert step.status == "conflict" and step.reasons == ("base_epoch_conflict",)
        assert store._frozen_sync_request(store.list_sync_intents()[0].intent.id) is None
        assert store.get_task(task.id).title == "Unsent local edit"
        assert store.read_sync_applied_snapshot().set_revision == 2
