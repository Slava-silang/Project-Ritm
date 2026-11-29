"""Historical SQLite layout only; no transport, accounts, queue processing or merge.

Keep existing v25 profiles and backup validation compatible. The legacy tables
are inert; desktop does not write synchronization data or contact a server.
"""

import sqlite3
from contextlib import closing

SYNC_OBJECTS = ("sync_binding", "sync_intents", "sync_intents_target")

SYNC_SCHEMA = (
    (
        "CREATE TABLE sync_binding (id INTEGER PRIMARY KEY CHECK"
        "(id=1), owner_id TEXT NOT NULL, device_id TEXT NOT NULL"
        ", server_id TEXT NOT NULL)"
    ),
    (
        "CREATE TABLE sync_intents (seq INTEGER PRIMARY KEY AUTO"
        "INCREMENT, id TEXT NOT NULL UNIQUE, context_id INTEGER "
        "NOT NULL CHECK(context_id=1) REFERENCES sync_binding(id"
        "), depends_on TEXT REFERENCES sync_intents(id), target_"
        "kind TEXT NOT NULL, target_id TEXT NOT NULL, action TEX"
        "T NOT NULL, desired_json TEXT)"
    ),
    "CREATE INDEX sync_intents_target ON sync_intents(target_kind,target_id,seq)",
)

OUTBOX_OBJECTS = ("sync_outbox",)

OUTBOX_SCHEMA = (
    (
        "CREATE TABLE sync_outbox (intent_id TEXT PRIMARY KEY NO"
        "T NULL REFERENCES sync_intents(id), request BLOB NOT NU"
        "LL CHECK(typeof(request)='blob'), request_hash TEXT NOT"
        " NULL, receipt BLOB CHECK(receipt IS NULL OR typeof(rec"
        "eipt)='blob'))"
    ),
)

CAPTURE_OBJECTS = ("sync_capture", "sync_task_presence")

CAPTURE_SCHEMA = (
    (
        "CREATE TABLE sync_capture (context_id INTEGER PRIMARY K"
        "EY CHECK(context_id=1) REFERENCES sync_binding(id), ena"
        "bled INTEGER NOT NULL CHECK(enabled IN (0,1)))"
    ),
    (
        "CREATE TABLE sync_task_presence (task_id TEXT PRIMARY K"
        "EY NOT NULL, context_id INTEGER NOT NULL CHECK(context_"
        "id=1) REFERENCES sync_binding(id), state TEXT NOT NULL "
        "CHECK(state IN ('live','retained','deleted','deferred')"
        "))"
    ),
)

REGULAR_CAPTURE_SCHEMA_V18 = (
    (
        "CREATE TABLE sync_regular_changes (seq INTEGER PRIMARY "
        "KEY AUTOINCREMENT, id TEXT NOT NULL UNIQUE, context_id "
        "INTEGER NOT NULL CHECK(context_id=1) REFERENCES sync_bi"
        "nding(id), after_intent_id TEXT REFERENCES sync_intents"
        "(id), kind TEXT NOT NULL CHECK(kind IN ('save','rollove"
        "r','stop','delete')), rule_id TEXT NOT NULL, root_id TE"
        "XT NOT NULL, before_json TEXT, after_json TEXT)"
    ),
)

REGULAR_CAPTURE_OBJECTS = ("sync_regular_changes", "sync_regular_roots")

REGULAR_CAPTURE_SCHEMA = (
    (
        "CREATE TABLE sync_regular_changes (seq INTEGER PRIMARY "
        "KEY AUTOINCREMENT, id TEXT NOT NULL UNIQUE, context_id "
        "INTEGER NOT NULL CHECK(context_id=1) REFERENCES sync_bi"
        "nding(id), after_intent_id TEXT REFERENCES sync_intents"
        "(id), kind TEXT NOT NULL CHECK(kind IN ('save','rollove"
        "r','stop','delete','restore','history','detach','root_s"
        "ave','root_restore','root_delete')), rule_id TEXT NOT N"
        "ULL, root_id TEXT NOT NULL, before_json TEXT, after_jso"
        "n TEXT, occurrence_day TEXT)"
    ),
    (
        "CREATE TABLE sync_regular_roots (root_id TEXT PRIMARY K"
        "EY NOT NULL, context_id INTEGER NOT NULL CHECK(context_"
        "id=1) REFERENCES sync_binding(id), rule_id TEXT NOT NUL"
        "L, day TEXT NOT NULL)"
    ),
)

PREPARED_OBJECTS = ("sync_prepared", "sync_identities", "sync_phase_acks")

PREPARED_SCHEMA = (
    (
        "CREATE TABLE sync_prepared (intent_id TEXT PRIMARY KEY "
        "NOT NULL REFERENCES sync_intents(id), metadata TEXT NOT"
        " NULL)"
    ),
    (
        "CREATE TABLE sync_identities (local_id TEXT PRIMARY KEY"
        " NOT NULL, remote_id TEXT NOT NULL UNIQUE, context_id I"
        "NTEGER NOT NULL CHECK(context_id=1) REFERENCES sync_bin"
        "ding(id))"
    ),
    (
        "CREATE TABLE sync_phase_acks (change_id TEXT NOT NULL, "
        "phase TEXT NOT NULL, intent_id TEXT NOT NULL REFERENCES"
        " sync_prepared(intent_id), PRIMARY KEY(change_id,phase)"
        ")"
    ),
)

SNAPSHOT_OBJECTS = ("sync_remote_snapshot",)

SNAPSHOT_SCHEMA = (
    (
        "CREATE TABLE sync_remote_snapshot (context_id INTEGER P"
        "RIMARY KEY CHECK(context_id=1) REFERENCES sync_binding("
        "id), pages BLOB NOT NULL CHECK(typeof(pages)='blob'))"
    ),
)

BLOCK_CAPTURE_OBJECTS = ("sync_block_changes",)

BLOCK_CAPTURE_SCHEMA = (
    (
        "CREATE TABLE sync_block_changes (seq INTEGER PRIMARY KE"
        "Y AUTOINCREMENT, id TEXT NOT NULL UNIQUE, context_id IN"
        "TEGER NOT NULL CHECK(context_id=1) REFERENCES sync_bind"
        "ing(id), after_intent_id TEXT REFERENCES sync_intents(i"
        "d), after_regular_id TEXT, kind TEXT NOT NULL CHECK(kin"
        "d IN ('save','delete','restore')), block_id TEXT NOT NU"
        "LL, before_json TEXT, after_json TEXT, CHECK(before_jso"
        "n IS NOT NULL OR after_json IS NOT NULL))"
    ),
)

INBOUND_OBJECTS = ("sync_applied_snapshot",)

INBOUND_SCHEMA = (
    (
        "CREATE TABLE sync_applied_snapshot (context_id INTEGER "
        "PRIMARY KEY CHECK(context_id=1) REFERENCES sync_binding"
        "(id), pages BLOB NOT NULL CHECK(typeof(pages)='blob'))"
    ),
)

LIFECYCLE_OBJECTS = (
    "completion_claims",
    "completion_claims_root",
    "calendar_orphans",
    "sync_capture_bases",
    "sync_inbound_versions",
    "sync_inbound_clock",
)

LIFECYCLE_SCHEMA = (
    (
        "CREATE TABLE sync_inbound_clock (context_id INTEGER PRI"
        "MARY KEY CHECK(context_id=1) REFERENCES sync_binding(id"
        "), started_us INTEGER NOT NULL)"
    ),
    (
        "CREATE TABLE sync_inbound_versions (context_id INTEGER "
        "NOT NULL CHECK(context_id=1) REFERENCES sync_binding(id"
        "), kind TEXT NOT NULL, id TEXT NOT NULL, revision INTEG"
        "ER NOT NULL, delete_epoch INTEGER NOT NULL, removed INT"
        "EGER NOT NULL CHECK(removed IN (0,1)), digest TEXT NOT "
        "NULL, live_digest TEXT, PRIMARY KEY(kind,id))"
    ),
    ("CREATE TABLE completion_claims (node_id TEXT PRIMARY KEY NOT NULL, root_id TEXT NOT NULL)"),
    "CREATE INDEX completion_claims_root ON completion_claims(root_id)",
    (
        "CREATE TABLE calendar_orphans (block_id TEXT PRIMARY KE"
        "Y NOT NULL REFERENCES work_blocks(id) ON DELETE CASCADE"
        ", title TEXT NOT NULL CHECK(length(title)>0))"
    ),
    (
        "CREATE TABLE sync_capture_bases (intent_id TEXT PRIMARY"
        " KEY NOT NULL REFERENCES sync_intents(id), revision INT"
        "EGER NOT NULL CHECK(revision>=1), delete_epoch INTEGER "
        "NOT NULL CHECK(delete_epoch>=0))"
    ),
)


def sanitize_legacy_metadata(path):
    """Only a validated staged copy: erase queue/context and compact freed pages."""
    with closing(sqlite3.connect(path)) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA journal_mode=DELETE")
        db.execute("PRAGMA secure_delete=ON")
        db.execute("UPDATE work_block_archive SET delete_epoch=NULL,revision=NULL")
        db.execute("DELETE FROM sync_inbound_clock")
        db.execute("DELETE FROM sync_inbound_versions")
        db.execute("DELETE FROM sync_capture_bases")
        db.execute("DELETE FROM sync_applied_snapshot")
        db.execute("DELETE FROM sync_block_changes")
        db.execute("DELETE FROM sync_remote_snapshot")
        db.execute("DELETE FROM sync_phase_acks")
        db.execute("DELETE FROM sync_identities")
        db.execute("DELETE FROM sync_prepared")
        db.execute("DELETE FROM sync_regular_roots")
        db.execute("DELETE FROM sync_regular_changes")
        db.execute("DELETE FROM sync_outbox")
        db.execute("DELETE FROM sync_intents")
        db.execute("DELETE FROM sync_capture")
        db.execute("DELETE FROM sync_task_presence")
        db.execute("DELETE FROM sync_binding")
        db.execute(
            "DELETE FROM sqlite_sequence WHERE name IN "
            "('sync_intents','sync_regular_changes','sync_block_changes')"
        )
        db.commit()
        db.execute("VACUUM")


def migrate_legacy_capture(db):
    """Preserve old rows without interpreting or sending their contents."""
    db.execute("ALTER TABLE sync_regular_changes RENAME TO sync_regular_changes_v18")
    for statement in REGULAR_CAPTURE_SCHEMA:
        db.execute(statement)
    columns = "seq,id,context_id,after_intent_id,kind,rule_id,root_id,before_json,after_json"
    db.execute(
        f"INSERT INTO sync_regular_changes ({columns}) "
        f"SELECT {columns} FROM sync_regular_changes_v18"
    )
    db.execute("DROP TABLE sync_regular_changes_v18")
