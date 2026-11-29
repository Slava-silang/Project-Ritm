"""Review-bound merge choices. Caller/runtime owns backup and user confirmation."""

from dataclasses import dataclass, replace
from hashlib import sha256

from ritm.integrations.sync_codec import OccurrenceRecord, RegularRecord, RemovalRecord, TaskRecord
from ritm.integrations.sync_inbound import _protected
from ritm.storage.sync_lifecycle import task_record
from ritm.storage.sync_snapshot import _pack


@dataclass(frozen=True, kw_only=True)
class MergePreview:
    token: str
    plan: object


class SyncMergeMixin:
    def _merge_token(self, incoming, protected_inputs):
        digest = sha256(_pack(incoming))
        digest.update(repr(sorted(protected_inputs, key=str)).encode())
        # Includes pending facts, bindings, identity reservations and local edits.
        # Only the digest leaves this method, never dump contents.
        for line in self._db.iterdump():
            digest.update(line.encode())
        return digest.hexdigest()

    def preview_sync_merge(self, incoming, *, protected_inputs=frozenset()):
        if self._db.in_transaction:
            raise ValueError("Предпросмотр требует отдельную транзакцию")
        with self._db:
            self._db.execute("BEGIN")
            plan = self._inbound_context(incoming, protected_inputs)[0]
            return MergePreview(token=self._merge_token(incoming, protected_inputs), plan=plan)

    def _resolve_sync_choices(self, plan, incoming, choices, token, protected_inputs):
        if choices is None:
            if token is not None:
                raise ValueError("Нет выбранных решений")
            return plan, ()
        if type(choices) is not dict or any(v not in ("local", "remote") for v in choices.values()):
            raise ValueError("Неизвестный выбор объединения")
        _protected(frozenset(choices))
        if type(token) is not str or token != self._merge_token(incoming, protected_inputs):
            raise ValueError("Данные изменились: обновите предпросмотр объединения")
        selectable = {
            d.key: d
            for d in plan.decisions
            if d.action == "conflict"
            and d.reason in ("bootstrap_difference", "bootstrap_delete", "local_changed")
        }
        if not choices.keys() <= selectable.keys():
            raise ValueError("Ожидающие изменения и занятые UUID нельзя перезаписать выбором")
        decisions, local_choices = [], []
        for d in plan.decisions:
            if d.key not in choices:
                decisions.append(d)
            elif choices[d.key] == "local":
                if type(d.local) is OccurrenceRecord and type(d.incoming.entity) not in (
                    OccurrenceRecord,
                    RemovalRecord,
                ):
                    raise ValueError(
                        "Роль истории изменилась. Выберите входящий вариант "
                        "или оставьте конфликт для отдельного решения."
                    )
                decisions.append(replace(d, action="keep", reason="explicit_local_choice"))
                local_choices.append(d)
            else:
                marker = type(d.incoming.entity) is RemovalRecord
                action = (
                    "retire_rule"
                    if marker and d.key[0] == "regular"
                    else "archive"
                    if marker
                    else "update"
                )
                decisions.append(replace(d, action=action, reason="explicit_remote_choice"))
        dependencies = ("category_unresolved", "parent_unresolved", "referenced_by_pending_root")
        if not any(
            d.action == "conflict" or (d.action == "defer" and d.reason not in dependencies)
            for d in decisions
        ):
            for i, d in enumerate(decisions):
                if d.action == "defer" and d.reason in dependencies:
                    if d.incoming is None:
                        continue
                    marker = type(d.incoming.entity) is RemovalRecord
                    required_by_local = d.key[0] == "category" and any(
                        type(c.local) in (TaskRecord, RegularRecord, OccurrenceRecord)
                        and task_record(c.local).task.category_id == d.key[1]
                        for c in local_choices
                    )
                    if marker and required_by_local:
                        decisions[i] = replace(d, action="keep", reason="explicit_local_dependency")
                        local_choices.append(d)
                    else:
                        action = "archive" if marker else "insert" if d.local is None else "update"
                        decisions[i] = replace(d, action=action, reason="resolved_dependency")
        return replace(plan, decisions=tuple(decisions)), tuple(
            sorted(local_choices, key=lambda d: 0 if d.key[0] == "category" else 1)
        )
