"""Local calendar archive and titles retained from existing desktop profiles."""

from datetime import UTC
from uuid import UUID

from ritm.domain.calendar import instant_us

CALENDAR_ARCHIVE_OBJECTS = ("work_block_archive",)
CALENDAR_ARCHIVE_SCHEMA = (
    "CREATE TABLE work_block_archive (block_id TEXT PRIMARY KEY NOT NULL "
    "REFERENCES work_blocks(id) ON DELETE CASCADE, "
    "source TEXT NOT NULL CHECK(source IN ('root','block')), archived_at TEXT NOT NULL, "
    "delete_epoch INTEGER, revision INTEGER, "
    "CHECK((delete_epoch IS NULL AND revision IS NULL) OR "
    "(typeof(delete_epoch)='integer' AND delete_epoch>=0 "
    "AND typeof(revision)='integer' AND revision>=1)))",
)


class CalendarArchiveMixin:
    def list_orphan_calendar_titles(self):
        """Display titles already retained in historical local profiles."""
        return {
            UUID(row[0]): row[1]
            for row in self._db.execute(
                "SELECT o.block_id,o.title FROM calendar_orphans o "
                "JOIN work_blocks b ON b.id=o.block_id "
                "LEFT JOIN nodes n ON n.id=b.task_id WHERE n.id IS NULL"
            )
        }

    def _stored_work_block(self, identifier):
        row = self._db.execute(
            "SELECT * FROM work_blocks WHERE id=?", (str(identifier),)
        ).fetchone()
        return self._read_work_block(row) if row else None

    def _archive_work_block(self, identifier, now, source, *, epoch=None, revision=None):
        if not self._db.in_transaction or source not in ("root", "block"):
            raise ValueError("Архив календаря требует общую транзакцию")
        instant_us(now)
        if self._stored_work_block(identifier) is None:
            return False
        before = self._db.execute(
            "SELECT * FROM work_block_archive WHERE block_id=?", (str(identifier),)
        ).fetchone()
        if before is not None and epoch is None:
            return False  # A root delete cannot take ownership of a separately deleted event.
        if before is not None and before["delete_epoch"] is not None and epoch is not None:
            if epoch < before["delete_epoch"] or (
                epoch == before["delete_epoch"] and revision < before["revision"]
            ):
                raise ValueError("Календарный архив не может вернуться к старому поколению")
            if epoch == before["delete_epoch"]:
                source = before[
                    "source"
                ]  # Same deletion, even if it reappeared after an omitted page.
                archived_at = before["archived_at"]
            else:
                archived_at = now.astimezone(UTC).isoformat()
        else:
            archived_at = before["archived_at"] if before else now.astimezone(UTC).isoformat()
        self._db.execute(
            "INSERT INTO work_block_archive VALUES (?,?,?,?,?) ON CONFLICT(block_id) "
            "DO UPDATE SET source=excluded.source,archived_at=excluded.archived_at,"
            "delete_epoch=excluded.delete_epoch,revision=excluded.revision",
            (str(identifier), source, archived_at, epoch, revision),
        )
        return True

    def _archive_linked_work_blocks(self, root, now):
        rows = self._db.execute(
            "SELECT id FROM work_blocks WHERE task_id=?", (str(root),)
        ).fetchall()
        for row in rows:
            self._archive_work_block(row[0], now, "root")

    def _restore_work_block(self, identifier, *, only_source=None):
        if not self._db.in_transaction:
            raise ValueError("Восстановление календаря требует общую транзакцию")
        sql = "DELETE FROM work_block_archive WHERE block_id=?"
        args = [str(identifier)]
        if only_source is not None:
            sql += " AND source=?"
            args.append(only_source)
        self._db.execute(sql, args)

    def _restore_linked_work_blocks(self, root):
        if not self._db.in_transaction:
            raise ValueError("Восстановление календаря требует общую транзакцию")
        self._db.execute(
            "DELETE FROM work_block_archive WHERE source='root' AND block_id IN "
            "(SELECT id FROM work_blocks WHERE task_id=?)",
            (str(root),),
        )

    def list_archived_work_blocks(self):
        rows = self._db.execute(
            "SELECT b.* FROM work_blocks b LEFT JOIN work_block_archive a ON a.block_id=b.id "
            "LEFT JOIN nodes n ON n.id=b.task_id WHERE a.block_id IS NOT NULL OR "
            "(b.task_id IS NOT NULL AND n.id IS NULL) ORDER BY b.starts_us,b.id"
        )
        return tuple(self._read_work_block(row) for row in rows)
