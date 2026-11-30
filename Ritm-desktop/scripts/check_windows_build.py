"""Verify an archived Windows bundle from a relocated folder and isolated PATH."""

import argparse
import json
import sqlite3
import subprocess
import tempfile
from contextlib import closing
from pathlib import Path
from zipfile import ZipFile

from build_windows import BUILD, assert_x64_pe, isolated_environment, smoke, write_json
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject
from release_inputs import digest

from ritm.storage.garden import GardenStore


def pdf_fixture(path):
    pdf = PdfWriter()
    page = pdf.add_blank_page(600, 800)
    font = DictionaryObject(
        {
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        }
    )
    page[NameObject("/Resources")] = DictionaryObject(
        {
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): font}),
        }
    )
    content = DecodedStreamObject()
    content.set_data(b"BT /F1 12 Tf 50 700 Td (Ritm PDF check) Tj ET")
    page[NameObject("/Contents")] = content
    pdf.write(path)


def check_schema_rejection(folder, working):
    profile = working / "временный профиль"
    env = isolated_environment() | {"QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"}
    # A new profile initializes the garden lazily after the user enables it.
    with GardenStore(profile / "garden.sqlite3", month="2026-11"):
        pass
    for name in ("tasks.sqlite3", "garden.sqlite3"):
        path = profile / name
        if not path.is_file():
            raise ValueError(f"Приложение не создало {name}")
        with closing(sqlite3.connect(path)) as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
            db.execute(f"PRAGMA user_version={version - 1}")
        expected = digest(path)
        result = subprocess.run(
            [str(folder / "ritm.exe"), "--smoke-test", "--profile", str(profile)],
            env=env,
            cwd=working,
            timeout=30,
        )
        if result.returncode != 3 or digest(path) != expected or (profile / "ritm.lock").exists():
            raise ValueError(f"Несовместимая база {name} не была отклонена без записи")
        with closing(sqlite3.connect(path)) as db:
            db.execute(f"PRAGMA user_version={version}")
    smoke(folder, working)


def check(archive):
    checksum = digest(archive)
    sidecar = archive.with_name(archive.name + ".sha256").read_text(encoding="ascii")
    if sidecar.split() != [checksum, archive.name]:
        raise ValueError("Не совпала контрольная сумма архива")
    with tempfile.TemporaryDirectory(prefix="Ритм проверка ", dir=BUILD) as temporary:
        working = Path(temporary)
        with ZipFile(archive) as package:
            package.extractall(working)
        folder = working / archive.stem
        manifest = folder / "bundle-manifest.json"
        expected = json.loads(manifest.read_text(encoding="utf-8"))
        actual = {
            p.relative_to(folder).as_posix(): digest(p)
            for p in folder.rglob("*")
            if p.is_file() and p != manifest
        }
        if actual != expected:
            raise ValueError("Состав архива отличается от манифеста")

        executable = folder / "ritm.exe"
        assert_x64_pe(executable, gui=True)
        smoke(folder, working)
        check_schema_rejection(folder, working)
        material = working / "Вложение с пробелами.txt"
        material.write_text("Проверка кириллицы", encoding="utf-8")
        env = isolated_environment()
        pdf = working / "Текстовый PDF.pdf"
        pdf_fixture(pdf)
        for path, content in ((material, "Проверка кириллицы"), (pdf, "Ritm PDF check")):
            result = subprocess.run(
                [str(executable), "--extract-text", str(path)],
                env=env,
                cwd=working,
                capture_output=True,
                check=True,
                timeout=20,
            )
            if json.loads(result.stdout).get("text", "").strip() != content:
                raise ValueError(f"Worker не вернул текст: {path.name}")
        cli = folder / "copilot/bin/copilot.exe"
        assert_x64_pe(cli)
        # Version only: no SDK server, authentication or user config.
        result = subprocess.run(
            [str(cli), "--version"],
            cwd=working,
            env=env
            | {
                "COPILOT_HOME": str(working / "copilot"),
                "GH_CONFIG_DIR": str(working / "gh"),
                "HOME": str(working),
                "USERPROFILE": str(working),
                "APPDATA": str(working / "appdata"),
                "LOCALAPPDATA": str(working / "localappdata"),
            },
            capture_output=True,
            check=True,
            timeout=30,
        )
        details = {
            "archive_sha256": checksum,
            "payload_files": len(actual),
            "profile_reopened": True,
            "older_task_and_garden_schemas_rejected_without_writes": True,
            "gui_subsystem": True,
            "text_worker": True,
            "pdf_worker": True,
            "copilot_cli": result.stdout.decode("utf-8", errors="replace").strip(),
        }
    write_json(BUILD / (archive.stem + "-verification.json"), details)
    print(json.dumps(details, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    check(parser.parse_args().archive.resolve())


if __name__ == "__main__":
    main()
