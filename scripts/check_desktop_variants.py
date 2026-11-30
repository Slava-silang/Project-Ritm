"""Check shared desktop inputs without overwriting deliberate storage differences."""

import argparse
import json
import tomllib
from pathlib import Path

from release_inputs import selected_files

STORAGE_VARIANTS = {
    "src/ritm/storage/sqlite.py",
    "src/ritm/storage/recurrence.py",
    "src/ritm/storage/backup.py",
    "src/ritm/storage/calendar_archive.py",
}
BUILD_SHARED = {
    "uv.lock",
    "pysidedeploy.spec",
    ".python-version",
    ".gitattributes",
    "scripts/build_linux.py",
    "scripts/release_inputs.py",
    "scripts/check_prepared.py",
    "scripts/install_launcher.py",
    "scripts/install_linux.py",
}


def runtime(root):
    config = json.loads((root / "packaging/desktop-inputs.json").read_text())
    return {
        path.relative_to(root).as_posix(): path for path in selected_files(root, config).values()
    }


def same_source(first, second):
    if first.suffix in {".py", ".qml", ".json", ".lock", ".spec", ".toml"} or first.name in {
        ".python-version",
        ".gitattributes",
    }:
        return first.read_text(encoding="utf-8") == second.read_text(encoding="utf-8")
    return first.read_bytes() == second.read_bytes()


def check(root):
    full = root / "Ritm-desktop-server"
    offline = root / "Ritm-desktop"
    original, connected, standalone = runtime(root), runtime(full), runtime(offline)
    errors = []
    if original.keys() != connected.keys():
        errors.append("Полный desktop не совпадает с исходным runtime allowlist")
    for name in original.keys() & connected.keys():
        if not same_source(original[name], connected[name]):
            errors.append(f"Общий исходник не перенесён в полный desktop: {name}")
    for name in connected.keys() - standalone.keys():
        if not Path(name).name.startswith(("sync_", "_sync_")):
            errors.append(f"Общий файл отсутствует в автономном desktop: {name}")
    extras = standalone.keys() - connected.keys()
    allowed = {"src/ritm/storage/database_compat.py"} | {
        f"assets/pets/{pet}.jpg" for pet in ("cat", "dog", "dragon")
    }
    if "src/ritm/storage/database_compat.py" not in extras or extras - allowed:
        errors.append("Неожиданное отличие состава автономного desktop")
    for name in (connected.keys() & standalone.keys()) - STORAGE_VARIANTS:
        if not same_source(connected[name], standalone[name]):
            errors.append(f"Расхождение общих desktop-файлов: {name}")
    for name in BUILD_SHARED:
        if not same_source(full / name, offline / name):
            errors.append(f"Расхождение общей конфигурации сборки: {name}")
    configs = []
    for folder in (full, offline):
        config = tomllib.loads((folder / "pyproject.toml").read_text())
        includes = (
            config.get("tool", {})
            .get("hatch", {})
            .get("build", {})
            .get("targets", {})
            .get("wheel", {})
            .get("force-include", {})
        )
        includes.pop("assets/pets", None)
        configs.append(config)
    if configs[0] != configs[1]:
        errors.append("Расхождение общей конфигурации pyproject.toml")
    if errors:
        raise ValueError("\n".join(errors))
    return len(connected), len(standalone)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        full, offline = check(args.root.resolve())
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from error
    print(f"Desktop variants checked: {full} full / {offline} offline runtime inputs")


if __name__ == "__main__":
    main()
