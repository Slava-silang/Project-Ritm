"""Atomic inbound lifecycle, merge and applied baseline. No transport."""

from dataclasses import dataclass, field, replace

from ritm.domain.calendar import instant_us
from ritm.domain.completion import remove_node
from ritm.integrations.sync_codec import (
    BlockRecord,
    CalendarRecord,
    CategoryRecord,
    OccurrenceRecord,
    RegularRecord,
    RemovalRecord,
    TaskRecord,
)
from ritm.integrations.sync_inbound import InboundPlan, _protected, plan_inbound
from ritm.integrations.sync_regular_changes import mapped_task_record, task_node_ids
from ritm.storage.codec import decode_task
from ritm.storage.sync_intents import _stored_uuid
from ritm.storage.sync_lifecycle import task_record
from ritm.storage.sync_snapshot import _contents, _pack, _unpack
from ritm.storage.sync_snapshot import _key as _entry_key

INBOUND_OBJECTS = ("sync_applied_snapshot",)
INBOUND_SCHEMA = (
    "CREATE TABLE sync_applied_snapshot (context_id INTEGER PRIMARY KEY CHECK(context_id=1) "
    "REFERENCES sync_binding(id), pages BLOB NOT NULL CHECK(typeof(pages)='blob'))",
)


@dataclass(frozen=True, kw_only=True)
class InboundApplyResult:
    status: str
    plan: InboundPlan = field(repr=False)
    reasons: tuple[str, ...] = ()
    changed: int = 0


def _nodes(task):
    return (task, *task.subtasks, *(i for c in task.subtasks for i in c.items))


class SyncInboundMixin:
    def _read_sync_applied_snapshot(self):
        row = self._db.execute(
            "SELECT pages FROM sync_applied_snapshot WHERE context_id=1"
        ).fetchone()
        if row is None:
            return None
        binding = self.get_sync_binding()
        if binding is None:
            raise ValueError("Применённый снимок потерял привязку")
        return _unpack(row[0], binding.server_id)

    def read_sync_applied_snapshot(self):
        if self._db.in_transaction:
            raise ValueError("Чтение требует отдельную транзакцию")
        with self._db:
            self._db.execute("BEGIN")
            return self._read_sync_applied_snapshot()

    def _inbound_context(self, incoming, protected_inputs=frozenset()):
        binding = self.get_sync_binding()
        if binding is None or not self.is_sync_task_capture_enabled():
            raise ValueError("Нужно явное подключение синхронизации")
        _pack(incoming)  # Full bounded validation, before inspecting caller-controlled records.
        if incoming.server_id != binding.server_id:
            raise ValueError("Снимок относится к другому серверу")
        self._validate_incoming_versions(incoming)
        applied = self._read_sync_applied_snapshot()
        identities = dict(self._read_sync_prepared_state().identities)
        inverse = {b: a for a, b in identities.items()}
        settings = next(
            (e.entity for e in (applied or incoming).entries if type(e.entity) is CalendarRecord),
            None,
        )
        if settings is None:
            raise ValueError("В снимке нет общего часового пояса")
        local = [settings, *(CategoryRecord(category=c) for c in self.list_categories())]
        hidden = set()
        for row in self._db.execute("SELECT id FROM nodes WHERE kind=0 ORDER BY id").fetchall():
            identifier = _stored_uuid(row[0])
            if self.is_skipped_occurrence(identifier):
                hidden.add(identities.get(identifier, identifier))
                continue
            task = self.get_task(identifier)
            record = self._regular_source_record(task)
            source = record.current if type(record) in (RegularRecord, OccurrenceRecord) else record
            mapping = {i: identities.get(i, i) for i in task_node_ids(task)}
            mapped = mapped_task_record(source, mapping)
            local.append(
                replace(record, current=mapped)
                if type(record) in (RegularRecord, OccurrenceRecord)
                else mapped
            )
        old_blocks = (
            {e.entity.block.id: e.entity for e in applied.entries if type(e.entity) is BlockRecord}
            if applied
            else {}
        )
        orphan_titles = self.list_orphan_calendar_titles()
        for block in self.list_work_blocks():
            root = identities.get(block.task_id, block.task_id)
            if root in hidden:
                continue
            previous = old_blocks.get(block.id)
            caption = (
                previous.archived_task_title
                if previous and root == previous.block.task_id
                else orphan_titles.get(block.id)
            )
            local.append(
                BlockRecord(block=replace(block, task_id=root), archived_task_title=caption)
            )
        current = {}
        from ritm.integrations.sync_operations import target_identity

        for record in local:
            current[target_identity(record)] = record
        protected = {("task", root) for root in hidden}
        for kind, identifier in _protected(protected_inputs):
            protected.add(
                (
                    kind,
                    identities.get(identifier, identifier)
                    if kind in ("task", "node")
                    else identifier,
                )
            )
        latest = {}
        for row in self._db.execute("SELECT id FROM sync_intents ORDER BY seq").fetchall():
            _, intent = self._sync_intent_row(_stored_uuid(row[0]))
            target = (
                identities.get(intent.target_id, intent.target_id)
                if intent.target_kind == "task"
                else intent.target_id
            )
            key = (intent.target_kind, target)
            frozen = self._frozen_sync_request(intent.id)
            latest[key] = frozen
            if frozen is None or frozen.receipt is None or frozen.receipt.status != "applied":
                protected.add(key)
            elif incoming.set_revision < frozen.receipt.revision:
                protected.add(key)
        acknowledged = set()
        remote = {
            (e.entity.entity_kind, e.entity.entity_id)
            if type(e.entity) is RemovalRecord
            else target_identity(e.entity): e
            for e in incoming.entries
        }
        for key, frozen in latest.items():
            if key in protected or frozen is None or frozen.receipt is None:
                continue
            record = current.get(key)
            if record is not None and record == frozen.operation.payload:
                acknowledged.add(key)
            elif record is None and frozen.operation.action == "delete":
                entry = remote.get(key)
                if entry is None or (
                    type(entry.entity) is not RemovalRecord
                    and entry.delete_epoch <= frozen.receipt.delete_epoch
                ):
                    protected.add(key)
                else:
                    acknowledged.add(key)
        for change in self._read_sync_regular_changes(binding):
            protected.add(("regular", change.rule_id))
            protected.add(("task", identities.get(change.root_id, change.root_id)))
        for change in self.list_sync_block_changes():
            protected.add(("block", change.block_id))
        # A local trash root is not an empty slot for bootstrap to overwrite.
        for row in self._db.execute(
            "SELECT i.id FROM task_identities i LEFT JOIN nodes n ON n.id=i.id WHERE n.id IS NULL"
        ).fetchall():
            root = identities.get(_stored_uuid(row[0]), _stored_uuid(row[0]))
            old = (
                next(
                    (
                        e
                        for e in applied.entries
                        if type(e.entity) is RemovalRecord
                        and e.entity.entity_kind == "task"
                        and e.entity.entity_id == root
                    ),
                    None,
                )
                if applied
                else None
            )
            fresh = remote.get(("task", root))
            remembered = self._db.execute(
                "SELECT removed,delete_epoch FROM sync_inbound_versions WHERE kind='task' AND id=?",
                (str(root),),
            ).fetchone()
            deleted_epoch = (
                old.delete_epoch
                if old is not None
                else remembered[1]
                if remembered and remembered[0]
                else None
            )
            restored = (
                deleted_epoch is not None
                and fresh is not None
                and type(fresh.entity) in (TaskRecord, RegularRecord, OccurrenceRecord)
                and fresh.delete_epoch > deleted_epoch
            )
            known_absent = (
                deleted_epoch is not None
                and fresh is not None
                and type(fresh.entity) is RemovalRecord
            )
            placeholder = (
                self._db.execute(
                    "SELECT 1 FROM calendar_orphans o JOIN work_blocks b ON b.id=o.block_id "
                    "WHERE b.task_id=? AND NOT EXISTS (SELECT 1 FROM trash WHERE task_id=?)",
                    (str(inverse.get(root, root)), str(inverse.get(root, root))),
                ).fetchone()
                is not None
            )
            if not (restored or known_absent or placeholder) and ("task", root) not in acknowledged:
                protected.add(("task", root))
        # Retained local file owners must never be reassigned to a foreign root.
        reserved = {}
        for row in self._db.execute("SELECT before_json FROM trash"):
            task = decode_task(row[0])
            for node in _nodes(task):
                reserved[identities.get(node.id, node.id)] = identities.get(task.id, task.id)
        for table in ("attachments", "material_links"):
            for row in self._db.execute(f"SELECT task_id,node_id FROM {table}"):
                root, node = _stored_uuid(row[0]), _stored_uuid(row[1])
                reserved[identities.get(node, node)] = identities.get(root, root)
        for entry in incoming.entries:
            record = entry.entity
            if type(record) in (TaskRecord, RegularRecord, OccurrenceRecord) and any(
                identifier in reserved and reserved[identifier] != task_record(record).task.id
                for identifier in task_node_ids(task_record(record).task)
            ):
                protected.add(("task", task_record(record).task.id))
        for row in self._db.execute("SELECT block_id FROM work_block_archive"):
            identifier = _stored_uuid(row[0])
            fresh = remote.get(("block", identifier))
            old = (
                next((e for e in applied.entries if _entry_key(e) == ("block", identifier)), None)
                if applied
                else None
            )
            if (
                fresh
                and type(fresh.entity) is BlockRecord
                and (old is None or type(old.entity) is not RemovalRecord)
                and not self._db.execute(
                    "SELECT 1 FROM sync_inbound_versions WHERE kind='block' AND id=? AND removed=1",
                    (str(identifier),),
                ).fetchone()
            ):
                protected.add(("block", identifier))
        # Retention/omission keeps local history. Its last accepted live digest
        # proves an unchanged body even though the latest baseline is a marker.
        from hashlib import sha256

        from ritm.integrations.sync_codec import encode_entity

        for key, record in current.items():
            row = self._db.execute(
                "SELECT live_digest FROM sync_inbound_versions WHERE kind=? AND id=?",
                (key[0], str(key[1])),
            ).fetchone()
            if row and row[0] == sha256(encode_entity(record)).hexdigest():
                acknowledged.add(key)
        plan = plan_inbound(
            local=tuple(local),
            incoming=incoming,
            accepted=applied,
            server_id=binding.server_id,
            protected=frozenset(protected),
            acknowledged_local=frozenset(acknowledged),
        )
        retained_categories = set()
        for row in self._db.execute("SELECT before_json FROM trash"):
            retained_categories.add(decode_task(row[0]).category_id)
        for root in hidden:
            task = self.get_task(inverse.get(root, root))
            if task:
                retained_categories.add(task.category_id)
        plan = replace(
            plan,
            decisions=tuple(
                replace(d, action="retain", reason="referenced_by_archived_history")
                if d.key[0] == "category"
                and d.action == "archive"
                and d.key[1] in retained_categories
                else d
                for d in plan.decisions
            ),
        )
        return plan, applied, identities, inverse

    def preview_sync_incoming(self, incoming, *, protected_inputs=frozenset()):
        if self._db.in_transaction:
            raise ValueError("Предпросмотр требует отдельную транзакцию")
        with self._db:
            self._db.execute("BEGIN")
            return self._inbound_context(incoming, protected_inputs)[0]

    def _incoming_known_sources(self, applied, identities):
        """Deletion counters from applied state or verified OWN effects, never raw cache."""
        from ritm.integrations.sync_operations import target_identity

        epochs = {
            (row[0], _stored_uuid(row[1])): row[2]
            for row in self._db.execute("SELECT kind,id,delete_epoch FROM sync_inbound_versions")
        }
        blocks = set()
        for entry in applied.entries if applied else ():
            record = entry.entity
            key = (
                (record.entity_kind, record.entity_id)
                if type(record) is RemovalRecord
                else target_identity(record)
            )
            epochs[key] = max(epochs.get(key, 0), entry.delete_epoch)
            if type(record) in (RegularRecord, OccurrenceRecord):
                root_key = ("task", record.current.task.id)
                epochs[root_key] = max(epochs.get(root_key, 0), entry.delete_epoch)
            if type(record) is BlockRecord:
                blocks.add(record.block.id)
        for row in self._db.execute("SELECT id FROM sync_intents ORDER BY seq").fetchall():
            frozen = self._frozen_sync_request(_stored_uuid(row[0]))
            if frozen is None or frozen.receipt is None or frozen.receipt.status != "applied":
                continue
            op = frozen.operation
            identifier = (
                identities.get(op.target_id, op.target_id)
                if op.target_kind == "task"
                else op.target_id
            )
            key = op.target_kind, identifier
            epochs[key] = max(epochs.get(key, 0), frozen.receipt.delete_epoch)
            if op.target_kind == "block":
                if type(op.payload) is BlockRecord:
                    blocks.add(op.target_id)
                elif op.action == "delete":
                    blocks.discard(op.target_id)
        return epochs, blocks

    def _incoming_retired_nodes(self, applied, identities):
        retired = {}
        for entry in applied.entries if applied else ():
            record = entry.entity
            if type(record) is RemovalRecord and record.entity_kind == "node":
                retired.setdefault(record.root_id, {})[record.entity_id] = record.delete_epoch
        for row in self._db.execute("SELECT node_id,kind,before_json FROM trash"):
            task = decode_task(row["before_json"])
            node = _stored_uuid(row["node_id"])
            root = identities.get(task.id, task.id)
            identifiers = {node}
            if row["kind"] == 0:
                identifiers = task_node_ids(task)
            elif row["kind"] == 1:
                child = next(child for child in task.subtasks if child.id == node)
                identifiers.update(item.id for item in child.items)
            for identifier in identifiers:
                canonical = identities.get(identifier, identifier)
                retired.setdefault(root, {}).setdefault(canonical, 0)
        return retired

    def _archive_incoming_pruned_nodes(self, previous, task, now):
        """Archive topmost removed branches; keep snapshots usable by ordinary restore."""
        kept = task_node_ids(task)
        selected = []
        for child in previous.subtasks:
            if child.id not in kept:
                selected.append(child.id)
            else:
                selected.extend(item.id for item in child.items if item.id not in kept)
        for identifier in selected:
            self._archive_node(
                previous.id,
                identifier,
                lambda current, node=identifier: remove_node(current, node),
                now,
                restore_event=True,
            )

    def apply_sync_incoming(
        self,
        incoming,
        *,
        bootstrap=False,
        protected_inputs=frozenset(),
        choices=None,
        merge_token=None,
    ):
        """Recompute under lock; bootstrap flag is caller intent, not a UI approval token.

        Runtime must arrange first-link backup/preview/approval before this API.
        Conflicts and pending local work keep the WHOLE batch unchanged.
        """
        if type(bootstrap) is not bool or self._db.in_transaction:
            raise ValueError("Нужны отдельная транзакция и явный режим объединения")
        with self._db:
            self._db.execute("BEGIN IMMEDIATE")
            plan, applied, identities, inverse = self._inbound_context(incoming, protected_inputs)
            plan, local_choices = self._resolve_sync_choices(
                plan, incoming, choices, merge_token, protected_inputs
            )
            if applied is None and not bootstrap:
                return InboundApplyResult(status="bootstrap_required", plan=plan)
            if (
                applied is not None
                and incoming.set_revision == applied.set_revision
                and _contents(applied) == _contents(incoming)
                and not choices
            ):
                return InboundApplyResult(status="unchanged", plan=plan)
            if plan.needs_resolution:
                return InboundApplyResult(
                    status="blocked",
                    plan=plan,
                    reasons=tuple(
                        sorted(
                            {d.reason for d in plan.decisions if d.action in ("conflict", "defer")}
                        )
                    ),
                )
            cache = self._read_sync_snapshot()
            if cache is not None and incoming.set_revision < cache.set_revision:
                return InboundApplyResult(status="needs_snapshot", plan=plan)
            reasons = set()
            now = self._clock()
            instant_us(now)  # Validate the archive timestamp before any write.
            epochs, known_blocks = self._incoming_known_sources(applied, identities)
            retired_nodes = self._incoming_retired_nodes(applied, identities)
            remote_entries = {_entry_key(entry): entry for entry in incoming.entries}
            deleting_roots = {
                task_record(d.local).task.id
                for d in plan.decisions
                if d.action == "archive" and d.key[0] in ("task", "occurrence")
            }
            available_roots = {
                identities.get(_stored_uuid(row[0]), _stored_uuid(row[0]))
                for row in self._db.execute("SELECT id FROM nodes WHERE kind=0")
            }
            available_roots.update(
                task_record(e.entity).task.id
                for e in incoming.entries
                if type(e.entity) in (TaskRecord, RegularRecord, OccurrenceRecord)
            )
            for d in plan.decisions:
                record = d.incoming.entity if d.incoming else None
                if d.action == "retire_rule" and d.incoming.delete_epoch <= epochs.get(d.key, 0):
                    reasons.add("inbound_delete_requires_epoch")
                if d.action == "archive":
                    if d.key[0] in ("task", "occurrence") and d.local is not None:
                        if d.incoming.delete_epoch <= epochs.get(d.key, 0):
                            reasons.add("inbound_delete_requires_epoch")
                        root_id = task_record(d.local).task.id
                        local_root = inverse.get(root_id, root_id)
                        for block in self.list_work_blocks(task_id=local_root):
                            if block.id in known_blocks:
                                effect = remote_entries.get(("block", block.id))
                                if effect is None or type(effect.entity) is not RemovalRecord:
                                    reasons.add("inbound_linked_calendar_effect_pending")
                    elif d.key[0] in ("block", "category"):
                        if d.incoming.delete_epoch <= epochs.get(d.key, 0):
                            reasons.add("inbound_delete_requires_epoch")
                if d.action in ("insert", "update", "transition") and type(record) is BlockRecord:
                    if (
                        record.block.task_id is not None
                        and record.block.task_id not in available_roots
                        and record.archived_task_title is None
                    ):
                        reasons.add("inbound_calendar_caption_required")
                if type(record) is BlockRecord and record.block.task_id in deleting_roots:
                    reasons.add("inbound_linked_calendar_effect_pending")
                if d.action in ("insert", "update", "transition") and type(record) in (
                    TaskRecord,
                    RegularRecord,
                    OccurrenceRecord,
                ):
                    record = task_record(record)
                    old = (
                        task_record(d.local).task
                        if type(d.local) in (TaskRecord, RegularRecord, OccurrenceRecord)
                        else None
                    )
                    if old is not None and old.id != record.task.id:
                        old = None
                    initial_choice = applied is None and d.reason == "explicit_remote_choice"
                    if old is not None and not task_node_ids(old) <= task_node_ids(record.task):
                        if not initial_choice and d.incoming.delete_epoch <= epochs.get(d.key, 0):
                            reasons.add("inbound_prune_requires_epoch")
                    if old is not None:
                        added = task_node_ids(record.task) - task_node_ids(old)
                        barriers = retired_nodes.get(record.task.id, {})
                        if any(
                            not initial_choice
                            and identifier in barriers
                            and d.incoming.delete_epoch
                            <= max(epochs.get(d.key, 0), barriers[identifier])
                            for identifier in added
                        ):
                            reasons.add("inbound_restore_requires_epoch")
            if reasons:
                return InboundApplyResult(
                    status="blocked", plan=plan, reasons=tuple(sorted(reasons))
                )
            changed = 0
            self._db.execute(
                "INSERT OR IGNORE INTO sync_inbound_clock VALUES (1,?)", (instant_us(now),)
            )
            chosen_local_keys = {d.key for d in local_choices}
            with self.suppress_sync_capture("incoming"):
                for kind in (
                    CategoryRecord,
                    TaskRecord,
                    OccurrenceRecord,
                    RegularRecord,
                    BlockRecord,
                ):
                    for d in plan.decisions:
                        record = d.incoming.entity if d.incoming else None
                        if (
                            d.action not in ("insert", "update", "transition")
                            or type(record) is not kind
                        ):
                            continue
                        if kind is CategoryRecord:
                            self._write_category(record.category)
                        elif kind in (TaskRecord, RegularRecord, OccurrenceRecord):
                            self._write_incoming_task(
                                record, inverse, now, bootstrap=applied is None, frame=incoming
                            )
                        else:
                            block = replace(
                                record.block,
                                task_id=inverse.get(record.block.task_id, record.block.task_id),
                            )
                            if block.task_id is not None:
                                self._db.execute(
                                    "INSERT OR IGNORE INTO task_identities VALUES (?)",
                                    (str(block.task_id),),
                                )
                            self._write_work_block(block, before=self._stored_work_block(block.id))
                            self._restore_work_block(block.id)
                            self._db.execute(
                                "DELETE FROM calendar_orphans WHERE block_id=?", (str(block.id),)
                            )
                            if record.archived_task_title is not None:
                                self._db.execute(
                                    "INSERT INTO calendar_orphans VALUES (?,?)",
                                    (str(block.id), record.archived_task_title),
                                )
                        changed += 1
                for d in plan.decisions:
                    if d.action == "archive" and d.key[0] in ("task", "occurrence"):
                        root = task_record(d.local).task.id
                        local_root = inverse.get(root, root)
                        self._archive_node(
                            local_root, local_root, lambda _: None, now, restore_event=True
                        )
                        changed += 1
                for d in plan.decisions:
                    if d.key in chosen_local_keys:
                        continue
                    record = d.incoming.entity if d.incoming else None
                    if (
                        type(record) is RemovalRecord
                        and record.entity_kind == "regular"
                        and record.reason != "retention"
                    ):
                        self._db.execute(
                            "UPDATE recurrence_occurrences SET state='active' "
                            "WHERE rule_id=? AND state='waiting'",
                            (str(record.entity_id),),
                        )
                        self._db.execute(
                            "DELETE FROM recurrence_rules WHERE id=?", (str(record.entity_id),)
                        )
                    if d.action == "archive" and d.key[0] == "category":
                        self._db.execute(
                            "UPDATE nodes SET category_id=NULL WHERE category_id=?",
                            (str(d.key[1]),),
                        )
                        self._db.execute("DELETE FROM categories WHERE id=?", (str(d.key[1]),))
                        changed += 1
                    if d.incoming:
                        self._apply_incoming_block_marker(
                            d.incoming, incoming, applied, inverse, now
                        )
                    if d.action == "keep" and type(record) is TaskRecord:
                        self._set_sync_task_presence(
                            inverse.get(record.task.id, record.task.id), "live"
                        )
                    if (
                        type(record) is RemovalRecord
                        and record.entity_kind == "task"
                        and record.reason in ("user_deleted", "retention")
                    ):
                        root = inverse.get(record.entity_id, record.entity_id)
                        self._db.execute(
                            "INSERT OR IGNORE INTO task_identities VALUES (?)", (str(root),)
                        )
                        self._set_sync_task_presence(
                            root, "retained" if record.reason == "retention" else "deleted"
                        )
            self._remember_sync_snapshot(incoming)
            self._db.execute(
                "INSERT INTO sync_applied_snapshot VALUES (1,?) "
                "ON CONFLICT(context_id) DO UPDATE SET pages=excluded.pages",
                (_pack(incoming),),
            )
            self._remember_incoming_versions(incoming)
            for decision in local_choices:
                self._queue_merge_local(decision)
            return InboundApplyResult(status="applied", plan=plan, changed=changed)
