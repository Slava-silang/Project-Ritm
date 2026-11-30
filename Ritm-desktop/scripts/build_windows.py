"""Build and audit the current desktop app on Windows x64."""

import argparse
import json
import os
import platform
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from importlib.metadata import version
from pathlib import Path

from release_inputs import copy_file, digest, prepare, verify

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
DIST = ROOT / "dist"
ICON = "src/ritm/assets/ritm.ico"
INSTALLER = "packaging/windows/ritm.iss"


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def checksum(path):
    path.with_name(path.name + ".sha256").write_text(
        f"{digest(path)}  {path.name}\n", encoding="ascii"
    )


def assert_x64_pe(path, *, gui=False):
    with path.open("rb") as stream:
        header = stream.read(64)
        if not header.startswith(b"MZ") or len(header) != 64:
            raise ValueError(f"Неверный формат PE: {path.name}")
        stream.seek(struct.unpack_from("<I", header, 60)[0])
        pe = stream.read(96)
    if pe[:6] != b"PE\0\0\x64\x86" or (gui and pe[92:94] != b"\x02\0"):
        raise ValueError(f"Неверная архитектура или подсистема PE: {path.name}")


def prepare_windows():
    extras = {
        ICON: "packaging/windows/ritm.ico",
        INSTALLER: INSTALLER,
        "build-info/scripts/build_windows.py": "scripts/build_windows.py",
    }
    for path in ROOT.iterdir():
        if path.is_file() and re.fullmatch(r"(LICENSE|COPYING)(\.[\w.-]+)?", path.name, re.I):
            extras[path.name] = path.name
    notices = {
        "Python/LICENSE.txt": Path(sys.base_prefix) / "LICENSE.txt",
        **{f"Qt/{p.name}": p for p in (ROOT / "packaging/windows/notices").glob("*.txt")},
    }
    return prepare(ROOT, BUILD / "prepared", extra_files=extras, extra_notices=notices)


def compiler_command(work, output, version_info):
    return [
        sys.executable,
        "-m",
        "nuitka",
        "--mode=standalone",
        "--enable-plugin=pyside6",
        "--include-qt-plugins=qml,platforms,imageformats,tls",
        "--include-package=ritm",
        "--include-package=copilot",
        "--include-distribution-metadata=github-copilot-sdk",
        "--include-package=tzdata",
        "--include-package-data=tzdata",
        "--include-module=keyring.backends.Windows",
        "--include-package=win32ctypes.core",
        "--noinclude-qt-translations",
        "--noinclude-dlls=Qt6Quick3D*",
        "--noinclude-dlls=Qt6Charts*",
        "--noinclude-dlls=Qt6WebEngine*",
        "--noinclude-dlls=*/qml/QtQuickEffectMaker/*",
        "--windows-console-mode=disable",
        "--windows-icon-from-ico=" + str(work / ICON),
        "--product-name=Ritm",
        "--file-description=Ritm Desktop",
        "--product-version=" + version_info,
        f"--include-data-dir={work / 'src/ritm/qml'}=ritm/qml",
        f"--include-data-dir={work / 'src/ritm/assets'}=ritm/assets",
        "--mingw64",
        "--assume-yes-for-downloads",
        "--jobs=4",
        "--lto=no",
        "--output-filename=ritm.exe",
        f"--output-dir={output}",
        f"--report={output / 'compilation-report.xml'}",
        str(work / "src/main.py"),
    ]


def finalize_payload(prepared, folder, report):
    exe = folder / "ritm.exe"
    assert_x64_pe(exe, gui=True)
    for relative, entry in report["files"].items():
        if relative.startswith(("vendor/copilot/bin/", "THIRD_PARTY/")) or "/" not in relative:
            if relative != "inputs.json":
                target = folder / relative.removeprefix("vendor/")
                copy_file(prepared / relative, target)
        if relative.startswith("src/ritm/") and not relative.endswith(".py"):
            if digest(folder / relative.removeprefix("src/")) != entry["sha256"]:
                raise ValueError(f"Ресурс изменён: {relative}")
    assert_x64_pe(folder / "copilot/bin/copilot.exe")
    for pattern in (
        "qwindows.dll",
        "qoffscreen.dll",
        "qschannelbackend.dll",
        "Qt6Network.dll",
        "Europe/Moscow",
    ):
        if not list(folder.rglob(pattern)):
            raise ValueError(f"Отсутствует компонент: {pattern}")
    for path in folder.rglob("*"):
        parts = {p.lower() for p in path.relative_to(folder).parts}
        if (
            path.is_symlink()
            or parts
            & {
                "tests",
                "server",
                "profiles",
                ".git",
                ".venv",
                "__pycache__",
                "sources",
                "review",
                "mockups",
                "docs",
                "build-info",
                "credentials.json",
                "tokens.json",
            }
            or path.name.startswith(".env")
            or re.search(r"\.(py|pyc|log|pem|key|db|sqlite3?)(-(wal|shm))?$", path.name, re.I)
        ):
            raise ValueError(f"Лишний файл в поставке: {path.relative_to(folder)}")
    copy_file(prepared / "inputs.json", folder / "build-inputs.json")
    manifest = folder / "bundle-manifest.json"
    write_json(
        manifest,
        {
            p.relative_to(folder).as_posix(): digest(p)
            for p in sorted(folder.rglob("*"))
            if p.is_file() and p != manifest
        },
    )


def isolated_environment():
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.upper().startswith(("PYTHON", "QT_", "QML", "VIRTUAL_ENV"))
    }
    env["PATH"] = str(Path(os.environ["SystemRoot"]) / "System32")
    return env


def smoke(folder, work):
    profile = work / "временный профиль"
    env = isolated_environment() | {"QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"}
    for _ in range(2):
        subprocess.run(
            [str(folder / "ritm.exe"), "--smoke-test", "--profile", str(profile)],
            cwd=work,
            env=env,
            check=True,
            timeout=60,
        )
    if not (profile / "tasks.sqlite3").is_file() or (profile / "ritm.lock").exists():
        raise ValueError("Smoke не открыл и не закрыл профиль")


def compile_bundle(prepared, report):
    work = Path(tempfile.mkdtemp(prefix="win-", dir=BUILD))
    # Nuitka may write bytecode during analysis. Keep the frozen inputs intact.
    snapshot = work / prepared.name
    shutil.copytree(prepared / "src", snapshot / "src")
    output = work / "output"
    output.mkdir()
    env = os.environ.copy()
    env.setdefault("NUITKA_CACHE_DIR", str(BUILD / "windows/nuitka-cache"))
    command = compiler_command(snapshot, output, report["version"])
    compile_log = work / "compile.log"
    write_json(work / "command.json", command)
    print(f"Компиляция: {compile_log}", flush=True)
    with compile_log.open("w", encoding="utf-8") as log:
        subprocess.run(
            command, env=env, cwd=snapshot, stdout=log, stderr=subprocess.STDOUT, check=True
        )
    return output / "main.dist", work


def build(prepared, report, compiled=None):
    if compiled is None:
        folder, work = compile_bundle(prepared, report)
        compiled = work
    else:
        snapshots = list(compiled.glob("ritm-*-win32-*"))
        if len(snapshots) != 1 or compiled.parent != BUILD:
            raise ValueError("Нужна рабочая папка компилятора внутри build")
        snapshot = snapshots[0]
        original = verify(BUILD / "prepared" / snapshot.name)
        essential = ("src/", "vendor/")

        def runtime_files(data):
            return {p: f["sha256"] for p, f in data["files"].items() if p.startswith(essential)}

        if (
            runtime_files(original) != runtime_files(report)
            or any(original[k] != report[k] for k in ("python", "dependencies", "tools", "target"))
            or any(
                digest(snapshot / p) != f["sha256"]
                for p, f in original["files"].items()
                if p.startswith("src/")
            )
        ):
            raise ValueError("Скомпилированный результат относится к другим runtime-входам")
        work = Path(tempfile.mkdtemp(prefix="win-package-", dir=BUILD))
        folder = work / "standalone"
        shutil.copytree(compiled / "output/main.dist", folder)
    log = (compiled / "compile.log").read_text(encoding="utf-8", errors="replace")
    compiler = re.search(r"Backend C compiler: (.+)", log)
    compilation = ET.parse(compiled / "output/compilation-report.xml")
    metadata = compilation.find("./metadata/included_metadata[@name='github-copilot-sdk']")
    if metadata is None:
        raise ValueError("Nuitka не встроил metadata Copilot SDK")
    modules = {module.get("name", "") for module in compilation.findall("./module")}
    if "ritm.storage.database_compat" not in modules or any(
        name.startswith("ritm.")
        and any(part.startswith(("sync_", "_sync_")) for part in name.split("."))
        for name in modules
    ):
        raise ValueError("Состав автономных Python-модулей не подтверждён")
    write_json(
        folder / "build-toolchain.json",
        {
            "compiler": compiler[1].rstrip(".") if compiler else None,
            "windows_build": platform.version(),
            "python": report["python"],
            "nuitka": report["tools"]["Nuitka"],
            "embedded_copilot_metadata": report["dependencies"]["github-copilot-sdk"],
            "schemas": report["schemas"],
        },
    )
    finalize_payload(prepared, folder, report)
    relocated = work / "Ритм перенос"
    shutil.copytree(folder, relocated)
    smoke(relocated, work)
    release = DIST / (prepared.name.replace("-win32-AMD64-", "-windows-x64-"))
    archive = release.with_name(release.name + ".zip")
    if any(p.exists() for p in (release, archive, archive.with_name(archive.name + ".sha256"))):
        raise ValueError(f"Результат уже существует: {release.name}")
    DIST.mkdir(exist_ok=True)
    shutil.copytree(folder, release)
    shutil.make_archive(str(release), "zip", root_dir=DIST, base_dir=release.name)
    checksum(archive)
    print(f"Папка: {release}\nАрхив: {archive}", flush=True)
    return release


def compile_installer(prepared, bundle, iscc, *, test=False):
    if not (bundle / "bundle-manifest.json").is_file():
        raise ValueError("Сначала нужна проверенная standalone-папка")
    inventory = json.loads((bundle / "bundle-manifest.json").read_text(encoding="utf-8"))
    actual = {
        p.relative_to(bundle).as_posix(): digest(p)
        for p in bundle.rglob("*")
        if p.is_file() and p != bundle / "bundle-manifest.json"
    }
    if actual != inventory or digest(bundle / "build-inputs.json") != digest(
        prepared / "inputs.json"
    ):
        raise ValueError("Состав папки изменён или относится к другому набору")
    output = BUILD if test else DIST
    name = bundle.name + ("-test-setup" if test else "-setup")
    result = output / (name + ".exe")
    if result.exists():
        raise ValueError(f"Установщик уже существует: {result}")
    version_info = verify(prepared)["version"]
    subprocess.run(
        [
            str(iscc),
            f"/DAppVersion={version_info}",
            f"/DPayload={bundle}",
            f"/DPayloadHash={digest(bundle / 'ritm.exe')}",
            f"/DPayloadBytes={sum(p.stat().st_size for p in bundle.rglob('*') if p.is_file())}",
            f"/O{output}",
            f"/F{name}",
            *(["/DTestInstall=1"] if test else []),
            str(prepared / INSTALLER),
        ],
        check=True,
        cwd=ROOT,
    )
    checksum(result)
    print(result)


def main():
    if (sys.platform, platform.machine().upper(), sys.version_info[:2]) != (
        "win32",
        "AMD64",
        (3, 12),
    ):
        raise SystemExit("Нужны Windows x64 и Python 3.12.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepared", type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--installer", type=Path, metavar="ISCC")
    parser.add_argument("--bundle", type=Path)
    parser.add_argument("--compiled", type=Path, help="Завершённая рабочая папка build/win-*")
    parser.add_argument("--test-install", action="store_true")
    args = parser.parse_args()
    prepared = args.prepared.resolve() if args.prepared else prepare_windows()
    report = verify(prepared)
    if (
        report["target"] != f"win32-{platform.machine()}"
        or report["python"] != platform.python_version()
    ):
        raise ValueError("Неверный стенд для подготовленного набора")
    for name, expected in (report["dependencies"] | report["tools"]).items():
        if version(name) != expected:
            raise ValueError(f"Не совпадает версия: {name}")
    print(f"Входной набор: {prepared} ({len(report['files'])} файлов)", flush=True)
    if args.prepare_only:
        print(
            subprocess.list2cmdline(
                compiler_command(prepared, BUILD / "dry-run", report["version"])
            )
        )
        return
    if args.bundle and not args.installer:
        parser.error("--bundle requires --installer")
    bundle = (
        args.bundle.resolve()
        if args.bundle
        else build(prepared, report, args.compiled.resolve() if args.compiled else None)
    )
    if args.installer:
        compile_installer(prepared, bundle, args.installer.resolve(), test=args.test_install)


if __name__ == "__main__":
    main()
