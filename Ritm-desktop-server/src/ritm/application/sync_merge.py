"""Initial merge review with a verified local backup; no network or UI side effects."""

from dataclasses import dataclass, field
from hashlib import sha256
from pathlib import Path

from ritm.storage.backup import create_backup, inspect_backup


@dataclass(frozen=True, kw_only=True)
class InitialMergeReview:
    token: str
    backup: Path
    backup_digest: str
    incoming: object = field(repr=False)
    plan: object = field(repr=False)
    protected_inputs: frozenset = field(repr=False)


class InitialMergeService:
    def __init__(self, store, profile):
        self.store, self.profile = store, Path(profile)
        # A backup of a different profile is not proof for this merge.
        rows = store._db.execute("PRAGMA database_list").fetchall()
        actual = next(Path(row[2]).resolve() for row in rows if row[1] == "main")
        if actual != (self.profile / "tasks.sqlite3").resolve():
            raise ValueError("Папка резервной копии не соответствует открытой базе")

    def review(self, incoming, folder, now, *, protected_inputs=frozenset()):
        before = self.store.preview_sync_merge(incoming, protected_inputs=protected_inputs)
        backup = create_backup(self.profile, Path(folder), now)
        after = self.store.preview_sync_merge(incoming, protected_inputs=protected_inputs)
        if before.token != after.token:
            raise ValueError("Данные изменились при создании копии: повторите предпросмотр")
        return InitialMergeReview(
            token=after.token,
            backup=backup,
            backup_digest=sha256(backup.read_bytes()).hexdigest(),
            incoming=incoming,
            plan=after.plan,
            protected_inputs=protected_inputs,
        )

    def apply(self, review, choices):
        if type(review) is not InitialMergeReview:
            raise ValueError("Нужен предпросмотр с резервной копией")
        if sha256(review.backup.read_bytes()).hexdigest() != review.backup_digest:
            raise ValueError("Резервная копия изменилась: повторите предпросмотр")
        inspect_backup(review.backup)
        return self.store.apply_sync_incoming(
            review.incoming,
            bootstrap=True,
            choices=choices,
            merge_token=review.token,
            protected_inputs=review.protected_inputs,
        )
