"""Prepare explicit desktop inputs, optionally compile them into a new Linux candidate."""

import argparse
import configparser
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

from release_inputs import copy_file, digest, prepare, verify


def verify_environment(report):
    if (
        report["target"] != f"{sys.platform}-{platform.machine()}"
        or report["python"] != platform.python_version()
    ):
        raise ValueError("Набор подготовлен для другой платформы или Python")
    for name, expected in (report["dependencies"] | report["tools"]).items():
        if version(name) != expected:
            raise ValueError(f"Изменилась версия зависимости: {name}")


def finalize_payload(prepared, output):
    """Copy vendor executables explicitly; Nuitka data flags do not copy program code."""
    report = verify(prepared)
    for prefix, destination in (
        ("vendor/copilot/bin", "copilot/bin"),
        ("THIRD_PARTY", "THIRD_PARTY"),
    ):
        for source in (prepared / prefix).rglob("*"):
            if source.is_file():
                target = output / destination / source.relative_to(prepared / prefix)
                if target.exists() and digest(target) != digest(source):
                    raise ValueError(f"Несовпадающий файл в результате компиляции: {target.name}")
                copy_file(source, target)
    for name in ("install_launcher.py", "install_linux.py"):
        installer = prepared / "build-info/scripts" / name
        if installer.is_file():
            copy_file(installer, output / name)
    if (prepared / "LICENSE").is_file():
        copy_file(prepared / "LICENSE", output / "LICENSE")
    copy_file(prepared / "inputs.json", output / "build-inputs.json")
    required = {
        rel.removeprefix("src/"): data
        for rel, data in report["files"].items()
        if rel.startswith("src/ritm/") and not rel.endswith(".py")
    }
    for rel, data in required.items():
        path = output / rel
        if not path.is_file() or path.is_symlink() or digest(path) != data["sha256"]:
            raise ValueError(f"В сборке отсутствует или изменён ресурс: {rel}")
    forbidden = {
        "tests",
        "server",
        "backend",
        "profiles",
        ".git",
        "__pycache__",
        "sources",
        "review",
        "mockups",
    }
    for path in output.rglob("*"):
        parts = path.relative_to(output).parts
        if path.is_symlink() and (
            not path.exists() or not path.resolve().is_relative_to(output.resolve())
        ):
            raise ValueError("Внешняя или повреждённая ссылка в поставке")
        if (
            set(parts) & forbidden
            or path.name.startswith(".env")
            or path.name in {"auth.json", "credentials.json", "tokens.json"}
            or re.search(r"\.(db|sqlite3?|pem|key|pyc)(-(wal|shm))?$", path.name, re.I)
        ):
            raise ValueError("Запрещённый файл в составе поставки")
    if any(
        path.is_file() and path not in {output / "install_launcher.py", output / "install_linux.py"}
        for path in output.rglob("*.py")
    ):
        raise ValueError("В standalone остались исходники Python")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Подготовка и компиляция desktop Linux без сервера"
    )
    parser.add_argument(
        "--prepare-only",
        action="store_true",
        help="Только подготовить проверенный набор; не компилировать",
    )
    parser.add_argument(
        "--prepared", type=Path, help="Использовать ранее подготовленный набор inputs.json"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Проверить сформированную команду pyside6-deploy без компиляции",
    )
    args = parser.parse_args(argv)
    if sys.platform != "linux" or sys.version_info[:2] != (3, 12):
        raise SystemExit(
            "Первая сборка проверяется на Linux/Python 3.12; Windows — отдельный этап."
        )
    root = Path(__file__).resolve().parents[1]
    build, dist = root / "build", root / "dist"
    build.mkdir(exist_ok=True)
    prepared = args.prepared.resolve() if args.prepared else prepare(root, build / "prepared")
    report = verify(prepared)
    verify_environment(report)
    print(f"Подготовленный набор: {prepared}", flush=True)
    print(
        f"Файлов: {len(report['files'])}; версия {report['version']}; профиль в набор не входит.",
        flush=True,
    )
    if args.prepare_only:
        return 0
    work = Path(tempfile.mkdtemp(prefix="compile-", dir=build))
    print(f"Рабочая папка компилятора: {work}", flush=True)
    shutil.copytree(prepared / "src", work / "src")
    config = configparser.ConfigParser()
    config.read(prepared / "pysidedeploy.spec")
    config["app"]["project_dir"] = str(work)
    config["app"]["exec_directory"] = str(work / "output")
    spec = work / "pysidedeploy.spec"
    with spec.open("w") as stream:
        config.write(stream)
    environment = os.environ.copy()
    environment["PATH"] = (
        str(Path(sys.executable).parent) + os.pathsep + environment.get("PATH", "")
    )
    environment.setdefault("NUITKA_CACHE_DIR", str(build / "nuitka-cache"))
    command = [str(Path(sys.executable).parent / "pyside6-deploy"), "-c", str(spec), "--no-install"]
    if args.dry_run:
        command.append("--dry-run")
    subprocess.run(command, cwd=work, env=environment, check=True)
    if args.dry_run:
        return 0
    outputs = list((work / "output").glob("*.dist"))
    if len(outputs) != 1 or not (outputs[0] / "ritm.bin").is_file():
        raise ValueError("Компилятор не создал единственную standalone-папку с ritm.bin")
    output = outputs[0]
    finalize_payload(prepared, output)
    with tempfile.TemporaryDirectory(prefix="ritm-build-check-") as temporary:
        profile_root = Path(temporary)
        env = environment | {
            "QT_QPA_PLATFORM": "offscreen",
            "QT_QUICK_BACKEND": "software",
            **{f"XDG_{key}_HOME": str(profile_root / key) for key in ("CONFIG", "DATA", "CACHE")},
        }
        subprocess.run(
            [str(output / "ritm.bin"), "--smoke-test"],
            cwd=profile_root,
            env=env,
            check=True,
            timeout=45,
        )
    finalize_payload(prepared, output)
    inventory = {
        p.relative_to(output).as_posix(): digest(p)
        for p in sorted(output.rglob("*"))
        if p.is_file()
    }
    (output / "bundle-manifest.json").write_text(
        json.dumps(inventory, sort_keys=True, indent=2) + "\n"
    )
    dist.mkdir(exist_ok=True)
    name = f"ritm-{report['version']}-linux-{platform.machine()}-{prepared.name.rsplit('-', 1)[1]}"
    destination = dist / name
    if destination.exists():
        raise ValueError("Готовый результат уже существует; прежняя поставка не перезаписывается")
    shutil.copytree(output, destination, symlinks=True)
    archive = Path(shutil.make_archive(str(destination), "gztar", root_dir=dist, base_dir=name))
    archive.with_suffix(archive.suffix + ".sha256").write_text(
        f"{digest(archive)}  {archive.name}\n"
    )
    print(f"Кандидат: {destination}\nАрхив: {archive}", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from error
