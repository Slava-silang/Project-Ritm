"""Validate local documentation navigation without network or application profiles."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]+)\)")
CORE = (
    "README.md",
    "docs/README.md",
    "docs/STATUS.md",
    "docs/TASKS.md",
    "docs/SPEC.md",
    "docs/ARCHITECTURE.md",
    "docs/DEVELOPMENT.md",
    "docs/TESTING.md",
    "docs/RELEASE_CHECKS.md",
    "docs/plans/POST_RELEASE_01.md",
)


def check(root):
    errors = []
    for name in CORE:
        if not (root / name).is_file():
            errors.append(f"Нет обязательного документа: {name}")
    active = [
        p
        for p in (root / "docs").rglob("*.md")
        if p.relative_to(root / "docs").parts[0] != "archive"
    ]
    active += [root / name for name in ("README.md", "AGENTS.md", "GLOSSARY.md")]
    active += list((root / "packaging").glob("*.md"))
    for folder in ("Ritm-desktop", "Ritm-desktop-server", "Ritm-server"):
        active += list((root / folder).glob("README.md"))
        active += list((root / folder / "packaging").glob("*.md"))
    count = 0
    for page in active:
        if not page.is_file():
            continue
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            for match in LINK.finditer(line):
                target = match.group(1).strip()
                if target.startswith("<") and ">" in target:
                    target = target[1 : target.index(">")]
                else:
                    target = target.split(' "', 1)[0]
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                count += 1
                path = (page.parent / unquote(parsed.path)).resolve()
                if not path.is_relative_to(root):
                    errors.append(f"{page.relative_to(root)}:{number}: ссылка вне проекта")
                elif not path.exists():
                    errors.append(f"{page.relative_to(root)}:{number}: нет {target}")
    manifest = root / "docs/archive/2026-12-02/MANIFEST.json"
    if not manifest.is_file():
        errors.append("Нет манифеста архивирования документации")
    else:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        for entry in data["documents"]:
            path = (root / entry["archive"]).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                errors.append("Нет архивного снимка внутри проекта")
            elif hashlib.sha256(path.read_bytes()).hexdigest() != entry["stored_sha256"]:
                errors.append(f"Изменён архивный снимок: {entry['archive']}")
        for entry in data["duplicates"]:
            canonical = root / entry["canonical"]
            duplicate = root / entry["removed"]
            if not canonical.is_file():
                errors.append(f"Нет канонического отчёта: {entry['canonical']}")
            if duplicate.exists():
                errors.append(f"Возвращён удалённый дубликат: {entry['removed']}")
    return len(active), count, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    pages, links, errors = check(args.root.resolve())
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Documentation checked: {pages} active pages, {links} local links, archive hashes OK")


if __name__ == "__main__":
    main()
