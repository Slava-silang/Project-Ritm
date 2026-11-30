"""Installation transactions use synthetic bundles and disposable SQLite profiles."""

import hashlib
import importlib.util
import json
import platform
import sqlite3
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="Linux installer")

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
for name in ("install_launcher", "install_linux"):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
installer = sys.modules["install_linux"]


def bundle(root, version="0.1.0", schemas=None):
    root.mkdir()
    executable = root / "ritm.bin"
    executable.write_text('#!/bin/sh\nprintf "%s\\n" "$0"\n')
    executable.chmod(0o755)
    (root / "build-inputs.json").write_text(
        json.dumps(
            {
                "version": version,
                "target": f"linux-{platform.machine()}",
                "schemas": schemas or {"tasks": 25, "garden": 7},
            }
        )
    )
    (root / "bundle-manifest.json").write_text(
        json.dumps({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in root.iterdir()})
    )
    return root


def profile(data):
    root = data / "ProjectRitm/Ritm"
    root.mkdir(parents=True)
    for name, version in (("tasks.sqlite3", 25), ("garden.sqlite3", 7)):
        with sqlite3.connect(root / name) as db:
            db.execute(f"PRAGMA user_version={version}")
            db.execute("CREATE TABLE valuable (text TEXT)")
            db.execute("INSERT INTO valuable VALUES ('keep me')")
    for name in ("materials/book.pdf", "attachments/file.txt", "settings.json"):
        p = root / name
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(b"preserve contents")
    return root


def contents(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_install_update_uses_immutable_versions_and_preserves_profile(tmp_path):
    data = tmp_path / "Данные с пробелами"
    user = profile(data)
    before = contents(user)
    first = installer.install(bundle(tmp_path / "one"), data)
    base = data / "ritm/program"
    old_entry = (data / "applications/org.projectritm.Ritm.desktop").read_bytes()
    second = installer.install(bundle(tmp_path / "two", "0.1.1"), data)
    assert first != second and first.is_dir()
    assert (base / "current").resolve() == second
    assert old_entry == (data / "applications/org.projectritm.Ritm.desktop").read_bytes()
    started = subprocess.check_output([str(base / "launcher/ritm.bin")], text=True).strip()
    assert started == str(second / "ritm.bin")  # No mutable current path in the launched process.
    assert contents(user) == before
    assert installer.install(tmp_path / "two", data) == second  # Safe retry.


@pytest.mark.parametrize(
    "failure", ["copy", "activation", "space", "permissions", "opened_during_copy"]
)
def test_failures_keep_previous_program_and_profile(tmp_path, monkeypatch, failure):
    data = tmp_path / "data"
    user = profile(data)
    before = contents(user)
    previous = installer.install(bundle(tmp_path / "one"), data)
    source = bundle(tmp_path / "two", "0.1.1")
    if failure == "copy":

        def fail(*args, **kwargs):
            raise OSError("interrupted copy")

        monkeypatch.setattr(installer.shutil, "copytree", fail)
    elif failure == "activation":

        def fail(*args, **kwargs):
            raise OSError("cannot write menu entry")

        monkeypatch.setattr(installer, "register", fail)
    elif failure == "opened_during_copy":
        copy = installer.shutil.copytree

        def start_during_copy(*args, **kwargs):
            result = copy(*args, **kwargs)
            (user / "ritm.lock").write_text("application started")
            return result

        monkeypatch.setattr(installer.shutil, "copytree", start_during_copy)
    elif failure == "permissions":
        write = installer.atomic_write

        def fail(path, content, **kwargs):
            if kwargs.get("mode"):
                raise PermissionError("cannot set executable mode")
            write(path, content, **kwargs)

        monkeypatch.setattr(installer, "atomic_write", fail)
    else:
        monkeypatch.setattr(installer.shutil, "disk_usage", lambda _: SimpleNamespace(free=0))
    with pytest.raises((ValueError, OSError)):
        installer.install(source, data)
    assert (data / "ritm/program/current").resolve() == previous
    assert installer.verify_bundle(previous)[0]["version"] == "0.1.0"
    if failure == "opened_during_copy":
        (user / "ritm.lock").unlink()
    assert contents(user) == before
    launched = subprocess.check_output([str(data / "ritm/program/launcher/ritm.bin")], text=True)
    assert launched.strip() == str(previous / "ritm.bin")
    assert not list((data / "ritm/program/versions").glob(".stage-*"))


def test_rejects_downgrade_migration_running_profile_and_unowned_directory(tmp_path):
    data = tmp_path / "data"
    user = profile(data)
    previous = installer.install(bundle(tmp_path / "one"), data)
    for name, source in (
        ("downgrade", bundle(tmp_path / "old", "0.0.9")),
        ("migration", bundle(tmp_path / "new", "0.2.0", {"tasks": 26, "garden": 7})),
    ):
        with pytest.raises(ValueError):
            installer.install(source, data)
        assert (data / "ritm/program/current").resolve() == previous, name
    (user / "ritm.lock").write_text("application open")
    with pytest.raises(ValueError, match="закройте"):
        installer.install(tmp_path / "one", data)
    another = tmp_path / "foreign/ritm/program"
    another.mkdir(parents=True)
    (another / "valuable").write_text("do not overwrite")
    with pytest.raises(ValueError, match="занята"):
        installer.install(tmp_path / "one", tmp_path / "foreign")
    assert (another / "valuable").read_text() == "do not overwrite"


@pytest.mark.parametrize(
    "damage", ["changed", "extra", "link", "traversal", "directory_executable"]
)
def test_bundle_rejects_damage_before_installation(tmp_path, damage):
    source = bundle(tmp_path / "source")
    if damage == "changed":
        (source / "ritm.bin").write_bytes(b"modified")
    elif damage == "extra":
        (source / "unexpected").write_bytes(b"extra")
    elif damage == "link":
        (source / "external").symlink_to(tmp_path / "private")
    elif damage == "directory_executable":
        (source / "ritm.bin").unlink()
        (source / "ritm.bin").mkdir()
        p = source / "bundle-manifest.json"
        value = json.loads(p.read_text())
        del value["ritm.bin"]
        p.write_text(json.dumps(value))
    else:
        p = source / "bundle-manifest.json"
        value = json.loads(p.read_text())
        value["../private"] = "0" * 64
        p.write_text(json.dumps(value))
    with pytest.raises(ValueError):
        installer.install(source, tmp_path / "data")
    assert not (tmp_path / "data").exists()


def test_concurrent_install_and_stale_wal_are_rejected(tmp_path):
    import fcntl

    data = tmp_path / "data"
    source = bundle(tmp_path / "source")
    user = profile(data)
    installer.install(source, data)
    with (data / "ritm/program/.install.lock").open("rb") as held:
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with pytest.raises(ValueError, match="Другая установка"):
            installer.install(source, data)
    (user / "tasks.sqlite3-wal").write_bytes(b"unfinished transaction")
    with pytest.raises(ValueError, match="завершения записи"):
        installer.install(source, data)


def test_real_tasks_garden_and_materials_remain_unchanged(tmp_path):
    from ritm.domain.tasks import Task
    from ritm.storage.garden import GardenStore
    from ritm.storage.sqlite import TaskStore

    data = tmp_path / "data"
    user = data / "ProjectRitm/Ritm"
    user.mkdir(parents=True)
    task = Task(title="Сохранить лабораторную")
    with TaskStore(user / "tasks.sqlite3") as store:
        store.create_task(task)
    with GardenStore(user / "garden.sqlite3", month="2026-11"):
        pass
    (user / "materials").mkdir()
    (user / "materials/book.pdf").write_bytes(b"temporary example material")
    before = contents(user)
    installer.install(bundle(tmp_path / "one"), data)
    installer.install(bundle(tmp_path / "two", "0.1.1"), data)
    assert contents(user) == before
    with TaskStore(user / "tasks.sqlite3") as store:
        assert store.get_task(task.id) == task
    with GardenStore(user / "garden.sqlite3") as store:
        assert store._db.execute("PRAGMA user_version").fetchone()[0] == 7


def test_explicit_custom_profile_is_retained_and_cannot_silently_change(tmp_path):
    data = tmp_path / "data"
    custom = profile(tmp_path / "Пользовательские данные")
    before = contents(custom)
    source = bundle(tmp_path / "source")
    installer.install(source, data, profile=custom)
    wrapper = data / "ritm/program/launcher/ritm.bin"
    assert str(custom) in wrapper.read_text()
    installer.install(source, data, profile=custom)
    with pytest.raises(ValueError, match="изменён"):
        installer.install(
            source, data
        )  # Missing --profile cannot silently change the launch target.
    assert contents(custom) == before
    with pytest.raises(ValueError, match="вне папки"):
        installer.install(source, data, profile=data / "ritm/program/profile")


def test_version_directory_cannot_redirect_outside_installation(tmp_path):
    data = tmp_path / "data"
    old = installer.install(bundle(tmp_path / "old"), data)
    source = bundle(tmp_path / "new", "0.1.1")
    report, identity = installer.verify_bundle(source)
    target = data / f"ritm/program/versions/{report['version']}-{identity}"
    target.symlink_to(source, target_is_directory=True)
    with pytest.raises(ValueError, match="заменена ссылкой"):
        installer.install(source, data)
    assert (data / "ritm/program/current").resolve() == old


def test_shipped_installer_cli_does_not_modify_verified_bundle(tmp_path, monkeypatch):
    source = bundle(tmp_path / "Поставка с пробелами")
    for name in ("install_linux.py", "install_launcher.py"):
        (source / name).write_bytes((SCRIPTS / name).read_bytes())
    (source / "bundle-manifest.json").write_text(
        json.dumps(
            {
                p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                for p in source.iterdir()
                if p.name != "bundle-manifest.json"
            }
        )
    )
    data = tmp_path / "data"
    user = profile(data)
    before, delivered = contents(user), contents(source)
    monkeypatch.setenv("XDG_DATA_HOME", str(data))
    monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)
    monkeypatch.delenv("PYTHONPYCACHEPREFIX", raising=False)
    for _ in range(2):
        result = subprocess.run(
            [sys.executable, str(source / "install_linux.py")],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            timeout=30,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        assert contents(source) == delivered
        assert contents(user) == before
