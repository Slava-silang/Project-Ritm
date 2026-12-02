"""Windows shell identity and read-only preflight for the packaged application."""

import sqlite3
from contextlib import closing


def register_process():
    from ctypes import windll, wintypes

    windll.shell32.SetCurrentProcessExplicitAppUserModelID("ProjectRitm.Ritm.Desktop")
    create_mutex = windll.kernel32.CreateMutexW
    create_mutex.argtypes = (wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR)
    create_mutex.restype = wintypes.HANDLE
    # The kernel closes the handle when this process exits. Setup checks existence.
    create_mutex(None, False, "Local\\ProjectRitm.Ritm.Desktop.Running")


def check_profile_schema(profile):
    from ritm.storage import garden, sqlite

    for name, storage in (("tasks.sqlite3", sqlite), ("garden.sqlite3", garden)):
        path = profile / name
        if not path.exists():
            continue
        try:
            # A read-only connection observes committed WAL state without modifying the database.
            with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
                application = db.execute("PRAGMA application_id").fetchone()[0]
                schema = db.execute("PRAGMA user_version").fetchone()[0]
        except sqlite3.Error as error:
            raise ValueError(f"Не удалось проверить базу {name}.") from error
        if application != storage.APPLICATION_ID or schema != storage.SCHEMA_VERSION:
            raise ValueError(
                f"База {name} несовместима с этой сборкой (схема {schema}, "
                f"ожидается {storage.SCHEMA_VERSION}). Данные не изменены. "
                "Откройте профиль в прежней версии и создайте резервную копию. "
                "Автоматическая миграция в Windows-поставке отключена."
            )
