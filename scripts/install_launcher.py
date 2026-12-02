"""Register a Linux menu entry for an unpacked Ritm bundle; never alter its profile."""

import argparse
import os
import tempfile
from pathlib import Path

APP_ID = "org.projectritm.Ritm"
MARKER = "X-Ritm-Launcher=true"
ICON = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
<rect width="128" height="128" rx="28" fill="#397d68"/>
<path fill="white" fill-rule="evenodd" d="M36 27h29c23 0 34 12 34 30S88 87 65 87H52v20H36V27z
M52 42v30h13c12 0 18-5 18-15s-6-15-18-15H52z"/>
</svg>"""


def exec_value(path):
    value = str(path)
    if "=" in value or any(ord(c) < 32 for c in value):
        raise ValueError("Путь программы содержит неподдерживаемые символы")
    value = value.replace("%", "%%")
    for character in ("\\", '"', "`", "$"):
        value = value.replace(character, "\\" + character)
    # Desktop string decoding happens before Exec argument decoding.
    return '"' + value.replace("\\", "\\\\") + '"'


def sync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def atomic_write(path, content, *, mode=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            if mode is not None:
                os.fchmod(stream.fileno(), mode)
            os.fsync(stream.fileno())
            os.replace(temporary, path)
            sync_directory(path.parent)
        finally:
            temporary.unlink(missing_ok=True)


def register(bundle, data_home, *, remove=False):
    data_home = data_home.expanduser()
    if not data_home.is_absolute():
        raise ValueError("Папка XDG_DATA_HOME должна быть абсолютной")
    entry = data_home / "applications" / f"{APP_ID}.desktop"
    icon = data_home / "icons/hicolor/scalable/apps" / f"{APP_ID}.svg"
    if entry.is_symlink() or icon.is_symlink():
        raise ValueError("Ярлык или иконка являются символической ссылкой")
    previous_entry = entry.read_bytes() if entry.exists() else None
    previous_icon = icon.read_bytes() if icon.exists() else None
    if previous_entry is not None and MARKER not in previous_entry.decode("utf-8"):
        raise ValueError("Ярлык с таким именем создан другой программой; он сохранён")
    if remove:
        if previous_entry is None:
            return entry
        entry.unlink()
        if previous_icon == ICON.encode():
            icon.unlink()
        return entry
    executable = bundle.expanduser().absolute() / "ritm.bin"
    if not executable.is_file() or not os.access(executable, os.X_OK):
        raise ValueError("В папке нет исполняемого ritm.bin")
    if previous_icon is not None and previous_icon != ICON.encode():
        raise ValueError("Иконка с таким именем изменена пользователем; она сохранена")
    content = (
        "[Desktop Entry]\nType=Application\nName=Ритм\n"
        "Comment=Задачи и время\n"
        f"Exec={exec_value(executable)}\nIcon={APP_ID}\n"
        "Terminal=false\nCategories=Office;\n"
        f"StartupNotify=true\nStartupWMClass=Ritm\n{MARKER}\n"
    ).encode()
    try:
        atomic_write(icon, ICON.encode())
        atomic_write(entry, content)
    except OSError:
        for path, previous in ((entry, previous_entry), (icon, previous_icon)):
            if previous is None:
                path.unlink(missing_ok=True)
            elif not path.is_file() or path.read_bytes() != previous:
                atomic_write(path, previous)
        raise
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--remove", action="store_true", help="Удалить только ярлык и его иконку")
    args = parser.parse_args()
    if os.name != "posix" or not os.sys.platform.startswith("linux"):
        raise SystemExit("Этот инструмент предназначен для Linux")
    data = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share"))
    try:
        entry = register(args.bundle, data, remove=args.remove)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print(f"Ярлык {'удалён' if args.remove else 'создан'}: {entry}")
    print("Папка программы и пользовательские данные не изменялись.")


if __name__ == "__main__":
    main()
