"""Transaction-private incoming lifecycle and durable local reward/causal evidence."""

from dataclasses import replace
from uuid import uuid4

from ritm.integrations.sync_codec import (
    CalendarRecord,
    OccurrenceRecord,
    RegularRecord,
    RemovalRecord,
    TaskRecord,
)
from ritm.integrations.sync_regular_changes import mapped_task_record, task_node_ids
from ritm.storage.codec import encode_task
from ritm.storage.sync_intents import SyncIntent, _stored_uuid

LIFECYCLE_OBJECTS = (
    "completion_claims",
    "completion_claims_root",
    "calendar_orphans",
    "sync_capture_bases",
    "sync_inbound_versions",
    "sync_inbound_clock",
)
LIFECYCLE_SCHEMA = (
    "CREATE TABLE sync_inbound_clock (context_id INTEGER PRIMARY KEY CHECK(context_id=1) "
    "REFERENCES sync_binding(id), started_us INTEGER NOT NULL)",
    "CREATE TABLE sync_inbound_versions (context_id INTEGER NOT NULL CHECK(context_id=1) "
    "REFERENCES sync_binding(id), kind TEXT NOT NULL, id TEXT NOT NULL, revision INTEGER NOT NULL, "
    "delete_epoch INTEGER NOT NULL, removed INTEGER NOT NULL CHECK(removed IN (0,1)), "
    "digest TEXT NOT NULL, live_digest TEXT, PRIMARY KEY(kind,id))",
    "CREATE TABLE completion_claims (node_id TEXT PRIMARY KEY NOT NULL, root_id TEXT NOT NULL)",
    "CREATE INDEX completion_claims_root ON completion_claims(root_id)",
    "CREATE TABLE calendar_orphans (block_id TEXT PRIMARY KEY NOT NULL "
    "REFERENCES work_blocks(id) ON DELETE CASCADE, title TEXT NOT NULL CHECK(length(title)>0))",
    "CREATE TABLE sync_capture_bases (intent_id TEXT PRIMARY KEY NOT NULL "
    "REFERENCES sync_intents(id), revision INTEGER NOT NULL CHECK(revision>=1), "
    "delete_epoch INTEGER NOT NULL CHECK(delete_epoch>=0))",
)


def task_record(record):
    return record.current if type(record) in (RegularRecord, OccurrenceRecord) else record


class SyncLifecycleMixin:
    def _validate_incoming_versions(self, incoming):
        from hashlib import sha256

        from ritm.integrations.sync_codec import encode_entity
        from ritm.integrations.sync_inbound import _key

        for entry in incoming.entries:
            kind, identifier = _key(entry.entity)
            row = self._db.execute(
                "SELECT * FROM sync_inbound_versions WHERE kind=? AND id=?", (kind, str(identifier))
            ).fetchone()
            if row is None:
                continue
            digest = sha256(encode_entity(entry.entity)).hexdigest()
            if entry.revision < row["revision"] or entry.delete_epoch < row["delete_epoch"]:
                raise ValueError("Сущность старше ранее применённого состояния")
            if entry.revision == row["revision"] and (
                digest != row["digest"] or entry.delete_epoch != row["delete_epoch"]
            ):
                raise ValueError("Противоречащие данные ранее применённой версии")
            if (
                row["removed"]
                and type(entry.entity) is not RemovalRecord
                and entry.delete_epoch <= row["delete_epoch"]
            ):
                raise ValueError("Восстановление требует нового поколения")

    def _remember_incoming_versions(self, incoming):
        from hashlib import sha256

        from ritm.integrations.sync_codec import encode_entity
        from ritm.integrations.sync_inbound import _key

        for entry in incoming.entries:
            kind, identifier = _key(entry.entity)
            self._db.execute(
                "INSERT INTO sync_inbound_versions VALUES (1,?,?,?,?,?,?,?) "
                "ON CONFLICT(kind,id) DO UPDATE SET revision=excluded.revision, "
                "delete_epoch=excluded.delete_epoch,removed=excluded.removed, "
                "digest=excluded.digest, "
                "live_digest=COALESCE(excluded.live_digest,sync_inbound_versions.live_digest)",
                (
                    kind,
                    str(identifier),
                    entry.revision,
                    entry.delete_epoch,
                    int(type(entry.entity) is RemovalRecord),
                    sha256(encode_entity(entry.entity)).hexdigest(),
                    sha256(encode_entity(entry.entity)).hexdigest()
                    if type(entry.entity) is not RemovalRecord
                    else None,
                ),
            )

    def _remember_completion_claims(self, task):
        for node in (task, *task.subtasks):
            if node.completed:
                self._db.execute(
                    "INSERT OR IGNORE INTO completion_claims VALUES (?,?)",
                    (str(node.id), str(task.id)),
                )

    def _incoming_completion(self, task, *, bootstrap, previous, completed_at):
        if previous is None and not bootstrap:
            from ritm.domain.calendar import instant_us

            row = self._db.execute(
                "SELECT started_us FROM sync_inbound_clock WHERE context_id=1"
            ).fetchone()
            # First sight of a historical completion is not proof of new work.
            bootstrap = row is None or completed_at is None or instant_us(completed_at) <= row[0]
        claimed = {
            row[0]
            for row in self._db.execute(
                "SELECT node_id FROM completion_claims WHERE root_id=?", (str(task.id),)
            )
        }
        reward_before = replace(
            task,
            completed=str(task.id) in claimed,
            subtasks=tuple(
                replace(
                    c,
                    completed=str(c.id) in claimed,
                    items=tuple(replace(i, completed=str(c.id) in claimed) for i in c.items),
                )
                for c in task.subtasks
            ),
        )
        self._remember_completion_claims(task)
        if not bootstrap and any(
            n.completed and str(n.id) not in claimed for n in (task, *task.subtasks)
        ):
            self._garden_event(
                "remote_completion",
                {
                    "before": encode_task(reward_before),
                    "after": encode_task(task),
                },
                self._clock(),
            )

    def _write_incoming_task(self, record, inverse, now, *, bootstrap, frame):
        source = task_record(record)
        mapping = {i: inverse.get(i, i) for i in task_node_ids(source.task)}
        actual = mapped_task_record(source, mapping)
        previous = self.get_task(actual.task.id)
        # Snapshot claims before the ordinary owning writer seeds them.
        self._incoming_completion(
            actual.task, bootstrap=bootstrap, previous=previous, completed_at=actual.completed_at
        )
        self._db.execute("DELETE FROM recurrence_rules WHERE task_id=?", (str(actual.task.id),))
        self._db.execute(
            "DELETE FROM recurrence_occurrences WHERE task_id=?", (str(actual.task.id),)
        )
        if previous is not None:
            self._archive_incoming_pruned_nodes(previous, actual.task, now)
        self._write_task(actual.task, restore_root=previous is None, restore_event=True)
        if actual.completed_at is not None:
            from ritm.domain.calendar import instant_us

            self._db.execute(
                "INSERT INTO task_completion_dates VALUES (?,?) "
                "ON CONFLICT(task_id) DO UPDATE SET completed_us=excluded.completed_us",
                (str(actual.task.id), instant_us(actual.completed_at)),
            )
        else:
            self._db.execute(
                "DELETE FROM task_completion_dates WHERE task_id=?", (str(actual.task.id),)
            )
        if type(record) is RegularRecord:
            old = self._db.execute(
                "SELECT task_id FROM recurrence_rules WHERE id=?", (str(record.id),)
            ).fetchone()
            if old and old[0] != str(actual.task.id):
                old_task = self.get_task(_stored_uuid(old[0]))
                self._db.execute("DELETE FROM recurrence_rules WHERE id=?", (str(record.id),))
                if old_task and not old_task.completed:
                    self._db.execute(
                        "UPDATE recurrence_occurrences SET state='skipped' WHERE task_id=?",
                        (old[0],),
                    )
            self._db.execute(
                "INSERT INTO recurrence_rules VALUES (?,?,?,?,?)",
                (
                    str(record.id),
                    str(actual.task.id),
                    record.first_day.isoformat(),
                    record.interval_days,
                    record.current_day.isoformat(),
                ),
            )
            day = record.current_day
            settings = next(e.entity for e in frame.entries if type(e.entity) is CalendarRecord)
            from zoneinfo import ZoneInfo

            state = (
                "waiting" if day > now.astimezone(ZoneInfo(settings.timezone)).date() else "active"
            )
            self._db.execute(
                "INSERT INTO recurrence_occurrences VALUES (?,?,?,?)",
                (str(actual.task.id), str(record.id), day.isoformat(), state),
            )
            self._remember_regular_root(actual.task.id, record.id, day)
        elif type(record) is OccurrenceRecord:
            self._db.execute(
                "INSERT INTO recurrence_occurrences VALUES (?,?,?,'active')",
                (str(actual.task.id), str(record.rule_id), record.day.isoformat()),
            )
            self._remember_regular_root(actual.task.id, record.rule_id, record.day)
        self._set_sync_task_presence(
            actual.task.id,
            "deferred" if type(record) in (RegularRecord, OccurrenceRecord) else "live",
        )

    def _apply_incoming_block_marker(self, entry, incoming, applied, inverse, now):
        marker = entry.entity
        if (
            type(marker) is not RemovalRecord
            or marker.entity_kind != "block"
            or marker.reason != "user_deleted"
        ):
            return
        block = self._stored_work_block(marker.entity_id)
        if block is None:
            return
        root = next(
            (canonical for canonical, local in inverse.items() if local == block.task_id),
            block.task_id,
        )
        source = "block"
        for frame in (incoming, applied):
            if frame and any(
                type(e.entity) is RemovalRecord
                and e.entity.entity_kind == "task"
                and e.entity.entity_id == root
                and e.entity.reason == "user_deleted"
                and e.revision == entry.revision
                for e in frame.entries
            ):
                source = "root"
        if source == "block":
            for row in self._db.execute("SELECT id FROM sync_intents ORDER BY seq").fetchall():
                frozen = self._frozen_sync_request(_stored_uuid(row[0]))
                if (
                    frozen
                    and frozen.receipt
                    and frozen.receipt.status == "applied"
                    and frozen.operation.target_kind == "task"
                    and frozen.operation.action == "delete"
                    and frozen.operation.target_id == root
                    and frozen.receipt.revision == entry.revision
                ):
                    source = "root"
        self._archive_work_block(
            block.id, now, source, epoch=entry.delete_epoch, revision=entry.revision
        )

    def list_orphan_calendar_titles(self):
        return {
            _stored_uuid(row[0]): row[1]
            for row in self._db.execute(
                "SELECT o.block_id,o.title FROM calendar_orphans o "
                "JOIN work_blocks b ON b.id=o.block_id "
                "LEFT JOIN nodes n ON n.id=b.task_id WHERE n.id IS NULL"
            )
        }

    def _capture_incoming_base(self, intent):
        applied = self._read_sync_applied_snapshot()
        if applied is None:
            return
        from ritm.integrations.sync_inbound import _key

        entry = next(
            (
                e
                for e in applied.entries
                if _key(e.entity) == (intent.target_kind, intent.target_id)
            ),
            None,
        )
        if entry:
            self._db.execute(
                "INSERT INTO sync_capture_bases VALUES (?,?,?)",
                (str(intent.id), entry.revision, entry.delete_epoch),
            )

    def _captured_base_matches(self, intent, base):
        row = self._db.execute(
            "SELECT revision,delete_epoch FROM sync_capture_bases WHERE intent_id=?",
            (str(intent.id),),
        ).fetchone()
        return row is not None and row[0] <= base.revision and row[1] == base.delete_epoch

    def _queue_merge_local(self, decision):
        from ritm.integrations.sync_operations import target_identity

        local, entry = decision.local, decision.incoming
        if type(local) is TaskRecord and type(entry.entity) in (RegularRecord, OccurrenceRecord):
            before = entry.entity
            if type(before) is RegularRecord:
                self._record_regular_change("stop", before, local)
            else:
                self._record_regular_change(
                    "detach", before, local, lineage=(before.rule_id, before.day)
                )
            return
        if (
            type(local) in (RegularRecord, OccurrenceRecord)
            and type(entry.entity) is not RemovalRecord
        ):
            before = entry.entity
            if type(local) is RegularRecord:
                self._record_regular_change("save", before, local)
            else:
                self._record_regular_change(
                    "history", before, local, lineage=(local.rule_id, local.day)
                )
            return
        kind, identifier = target_identity(local)
        if type(local) is TaskRecord:
            self._ensure_category_dependency(local.task.category_id)
        action = "restore" if type(entry.entity) is RemovalRecord else "put"
        if kind in ("task", "regular", "occurrence"):
            self._set_sync_task_presence(
                task_record(local).task.id, "live" if kind == "task" else "deferred"
            )
        if type(local) is TaskRecord and type(entry.entity) is TaskRecord:
            if not task_node_ids(entry.entity.task) <= task_node_ids(local.task):
                action = "prune"
        parent = self._db.execute(
            "SELECT id FROM sync_intents ORDER BY seq DESC LIMIT 1"
        ).fetchone()
        intent = SyncIntent(
            id=uuid4(),
            target_kind=kind,
            target_id=identifier,
            action=action,
            payload=local,
            depends_on=_stored_uuid(parent[0]) if parent else None,
        )
        self._enqueue_sync_intent(intent)
