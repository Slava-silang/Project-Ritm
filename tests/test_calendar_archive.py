"""Durable local calendar visibility; incoming protocol integration is separate."""

import sqlite3
from uuid import UUID
from zipfile import ZipFile

import pytest
from test_calendar_events import START, event

from ritm.application.tasks import TaskService
from ritm.domain.calendar import WorkBlock
from ritm.domain.tasks import Task
from ritm.storage.backup import create_backup, inspect_backup
from ritm.storage.sqlite import SCHEMA_VERSION, TaskStore


def test_archive_survives_restart_and_backup_without_remote_stamps(tmp_path):
    profile = tmp_path / "profile"
    profile.mkdir()
    path = profile / "tasks.sqlite3"
    block = event()
    with TaskStore(path) as store:
        store.create_work_block(block)
        with store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._archive_work_block(block.id, START, "block", epoch=2, revision=4)
        assert store.get_work_block(block.id) is None
        assert not store.list_work_blocks()
        assert store.list_archived_work_blocks() == (block,)
    archive = create_backup(profile, tmp_path / "copies", START)
    inspect_backup(archive)
    copied = tmp_path / "copy.sqlite3"
    with ZipFile(archive) as zipped:
        copied.write_bytes(zipped.read("tasks.sqlite3"))
    with TaskStore(copied) as store:
        assert store.list_archived_work_blocks() == (block,)
        assert not store.list_work_blocks()
        row = store._db.execute("SELECT * FROM work_block_archive").fetchone()
        assert row["source"] == "block"
        assert row["delete_epoch"] is None and row["revision"] is None
    with TaskStore(path) as store:
        assert store._db.execute("SELECT delete_epoch FROM work_block_archive").fetchone()[0] == 2
        assert store._stored_work_block(block.id) == block


def test_root_restore_does_not_restore_independently_archived_block(tmp_path):
    task = Task(title="Root")
    first = WorkBlock(task_id=task.id, starts_at=event().starts_at, ends_at=event().ends_at)
    second = WorkBlock(task_id=task.id, starts_at=event().starts_at, ends_at=event().ends_at)
    with TaskStore(tmp_path / "tasks.sqlite3") as store:
        service = TaskService(store)
        service.create_task(task)
        store.create_work_block(first)
        store.create_work_block(second)
        with store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._archive_work_block(first.id, START, "block")
        trash = service.delete_node(task.id, task.id)
        assert len(store.list_archived_work_blocks()) == 2
        service.restore(UUID(trash))
        assert store.list_work_blocks() == (second,)
        assert store.list_archived_work_blocks() == (first,)


def test_archive_epoch_rollback_and_explicit_restore(tmp_path):
    block = event()
    with TaskStore(tmp_path / "tasks.sqlite3") as store:
        store.create_work_block(block)
        with store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._archive_work_block(block.id, START, "root", epoch=1, revision=2)
            store._archive_work_block(block.id, START, "block", epoch=1, revision=3)
        assert store._db.execute("SELECT source FROM work_block_archive").fetchone()[0] == "root"
        with pytest.raises(ValueError), store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._archive_work_block(block.id, START, "block", epoch=0, revision=4)
        assert store.list_archived_work_blocks() == (block,)
        with pytest.raises(RuntimeError), store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._restore_work_block(block.id)
            raise RuntimeError("Rollback restore")
        assert not store.list_work_blocks()
        with store._db:
            store._db.execute("BEGIN IMMEDIATE")
            store._restore_work_block(block.id)
        assert store.get_work_block(block.id) == block
        assert not store.list_archived_work_blocks()


def test_v23_migration_keeps_blocks_and_root_trash(tmp_path):
    path = tmp_path / "tasks.sqlite3"
    task = Task(title="Root")
    block = WorkBlock(task_id=task.id, starts_at=event().starts_at, ends_at=event().ends_at)
    with TaskStore(path) as store:
        service = TaskService(store)
        service.create_task(task)
        store.create_work_block(block)
        trash = service.delete_node(task.id, task.id)
    with sqlite3.connect(path) as db:
        from migration_support import drop_later_task_tables

        drop_later_task_tables(db, 23)
        db.execute("PRAGMA user_version=23")
    with TaskStore(path) as store:
        assert store._db.execute("PRAGMA user_version").fetchone()[0] == SCHEMA_VERSION
        assert store.list_archived_work_blocks() == (block,)
        TaskService(store).restore(UUID(trash))
        assert store.list_work_blocks() == (block,)
