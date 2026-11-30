"""Install a verified local Linux bundle; only same-schema upgrades are supported."""

import argparse
import hashlib
import json
import os
import platform
import re
import shlex
import shutil
import sqlite3
import sys
import tempfile
from contextlib import closing
from pathlib import Path

# A delivered installer must not add __pycache__ before verifying its own bundle.
if __name__ == "__main__":
    sys.dont_write_bytecode = True

from install_launcher import atomic_write, exec_value, register, sync_directory  # noqa: E402

MARKER = b"Ritm local installation v1\n"


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            value.update(chunk)
    return value.hexdigest()


def verify_bundle(folder):
    folder = folder.resolve()
    manifest = folder / "bundle-manifest.json"
    if manifest.is_symlink():
        raise ValueError("Манифест поставки является ссылкой")
    raw = manifest.read_bytes()
    files = json.loads(raw)
    if not isinstance(files, dict) or not files:
        raise ValueError("Повреждён манифест поставки")
    actual = set()
    for path in folder.rglob("*"):
        if path.is_symlink() and (
            Path(os.readlink(path)).is_absolute()
            or not path.exists()
            or not path.resolve().is_relative_to(folder)
        ):
            raise ValueError("Внешняя или повреждённая ссылка в поставке")
        if path.is_file():
            actual.add(path.relative_to(folder).as_posix())
    if actual != set(files) | {"bundle-manifest.json"}:
        raise ValueError("В поставке есть лишние или отсутствующие файлы")
    for name, expected in files.items():
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or relative.as_posix() != name:
            raise ValueError("Недопустимый путь в поставке")
        if not re.fullmatch(r"[a-f0-9]{64}", str(expected)):
            raise ValueError("Повреждена контрольная сумма")
        if digest(folder / relative) != expected:
            raise ValueError("Поставленные файлы изменены или повреждены")
    report = json.loads((folder / "build-inputs.json").read_text())
    if not isinstance(report, dict):
        raise ValueError("Повреждены сведения о сборке")
    if report.get("target") != f"linux-{platform.machine()}":
        raise ValueError("Поставка предназначена для другой платформы")
    version = report.get("version", "")
    if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Некорректная версия приложения")
    if (
        not isinstance(report.get("schemas"), dict)
        or set(report["schemas"]) != {"tasks", "garden"}
        or any(type(v) is not int or v < 1 for v in report["schemas"].values())
    ):
        raise ValueError("В поставке нет версий баз: пересоберите её новым инструментом")
    if not (folder / "ritm.bin").is_file() or not os.access(folder / "ritm.bin", os.X_OK):
        raise ValueError("ritm.bin не исполняемый")
    return report, hashlib.sha256(raw).hexdigest()[:16]


def check_profile(profile, schemas):
    if (profile / ".ritm-restore.json").exists():
        raise ValueError("Сначала завершите восстановление профиля в прежнем Ритме")
    if (profile / "ritm.lock").exists():
        raise ValueError("Сначала штатно закройте Ритм")
    for name, key in (("tasks.sqlite3", "tasks"), ("garden.sqlite3", "garden")):
        database = profile / name
        if not database.exists():
            continue
        wal = database.with_name(database.name + "-wal")
        if wal.exists() and wal.stat().st_size:
            raise ValueError("База требует завершения записи: откройте и штатно закройте Ритм")
        # Never create SHM/WAL or modify a user profile while checking its version.
        with closing(sqlite3.connect(database.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
        if version != schemas[key]:
            raise ValueError("Нужна миграция профиля: этот установщик её пока не выполняет")


def durable_tree(folder):
    for path in folder.rglob("*"):
        if path.is_file() and not path.is_symlink():
            with path.open("rb") as stream:
                os.fsync(stream.fileno())
    folders = [folder] + [p for p in folder.rglob("*") if p.is_dir() and not p.is_symlink()]
    for path in sorted(folders, key=lambda p: len(p.parts), reverse=True):
        sync_directory(path)


def switch_current(current, target):
    temporary = current.with_name(".next-current")
    temporary.unlink(missing_ok=True)
    try:
        temporary.symlink_to(target, target_is_directory=True)
        os.replace(temporary, current)
        sync_directory(current.parent)
    finally:
        temporary.unlink(missing_ok=True)


def install(bundle, data_home, *, profile=None):
    import fcntl

    bundle, data_home = bundle.resolve(), data_home.expanduser()
    if not data_home.is_absolute():
        raise ValueError("XDG_DATA_HOME должен быть абсолютным")
    report, identity = verify_bundle(bundle)
    if not all(os.access(path, os.X_OK) for path in ("/bin/sh", "/usr/bin/readlink")):
        raise ValueError("Для запуска из меню нужны /bin/sh и /usr/bin/readlink")
    base = data_home / "ritm/program"
    profile = (profile or data_home / "ProjectRitm/Ritm").expanduser().absolute()
    if profile.resolve().is_relative_to(base.resolve()):
        raise ValueError("Профиль должен храниться вне папки программы")
    check_profile(profile, report["schemas"])
    exec_value(base / "launcher/ritm.bin")  # Validate before changing anything.
    if bundle.is_relative_to(base.resolve()):
        raise ValueError("Выберите исходную поставку вне папки установленной программы")
    if base.is_symlink():
        raise ValueError("Папка установки является ссылкой")
    if base.exists() and any(base.iterdir()):
        if (
            not (base / ".ritm-install").is_file()
            or (base / ".ritm-install").read_bytes() != MARKER
        ):
            raise ValueError("Папка установки занята другими файлами")
    base.mkdir(parents=True, exist_ok=True)
    with (base / ".install.lock").open("a+b") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("Другая установка уже выполняется") from None
        atomic_write(base / ".ritm-install", MARKER)
        versions, current = base / "versions", base / "current"
        if versions.is_symlink() or (base / "launcher").is_symlink():
            raise ValueError("Каталоги установленной программы заменены ссылками")
        versions.mkdir(exist_ok=True)
        previous = os.readlink(current) if current.is_symlink() else None
        if current.exists() and previous is None:
            raise ValueError("Точка запуска занята другим файлом")
        if previous is not None:
            old = current.resolve(strict=True)
            if old.parent != versions.resolve():
                raise ValueError("Точка запуска указывает за пределы установленной программы")
            old_report, _ = verify_bundle(old)
            if tuple(map(int, report["version"].split("."))) < tuple(
                map(int, old_report["version"].split("."))
            ):
                raise ValueError("Установка более старой версии запрещена")
            if old_report["schemas"] != report["schemas"]:
                raise ValueError("Обновление с миграцией пока не поддерживается")
        check_profile(profile, report["schemas"])
        destination = versions / f"{report['version']}-{identity}"
        if destination.is_symlink():
            raise ValueError("Папка версии заменена ссылкой")
        if destination.exists():
            if verify_bundle(destination) != (report, identity):
                raise ValueError("Папка версии изменена")
        else:
            required = sum(p.stat().st_size for p in bundle.rglob("*") if p.is_file())
            if shutil.disk_usage(base).free < required + 50 * 1024 * 1024:
                raise ValueError("Недостаточно свободного места для новой версии")
            with tempfile.TemporaryDirectory(prefix=".stage-", dir=versions) as temporary:
                stage = Path(temporary) / "payload"
                shutil.copytree(bundle, stage, symlinks=True)
                verify_bundle(stage)
                durable_tree(stage)
                os.replace(stage, destination)
                sync_directory(versions)
        launch = base / "launcher/ritm.bin"
        wrapper = (
            "#!/bin/sh\nset -eu\n"
            f"target=$(/usr/bin/readlink -f -- {shlex.quote(str(current))})\n"
            f'exec "$target/ritm.bin" --profile {shlex.quote(str(profile))} "$@"\n'
        ).encode()
        if launch.exists() and launch.read_bytes() != wrapper:
            raise ValueError("Файл запуска изменён пользователем; он сохранён")
        atomic_write(launch, wrapper, mode=0o755)
        check_profile(profile, report["schemas"])
        try:
            switch_current(current, str(destination.relative_to(base)))
            register(base / "launcher", data_home)
        except BaseException:
            if previous is None:
                current.unlink(missing_ok=True)
            else:
                switch_current(current, previous)
            raise
        return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--profile", type=Path, help="Существующий нестандартный профиль")
    args = parser.parse_args()
    if os.sys.version_info < (3, 9):
        raise SystemExit("Для установщика нужен Python 3.9 или новее")
    if os.sys.platform != "linux":
        raise SystemExit("Установка поддерживается только на Linux")
    data = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share"))
    try:
        destination = install(args.bundle, data, profile=args.profile)
    except (OSError, ValueError, sqlite3.Error) as error:
        raise SystemExit(str(error)) from error
    print(f"Ритм установлен: {destination}")
    print("Запустите Ритм из меню. Профиль сохранён. Ранее установленные версии не удалялись.")


if __name__ == "__main__":
    main()
