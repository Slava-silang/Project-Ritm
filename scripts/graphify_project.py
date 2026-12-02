"""Pinned, local-only Graphify integration for this repository's developer skill."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / ".tools/graphify"
CONFIG = ROOT / "tools/graphify"
SCOPES = ("src", "docs", "tests", "scripts")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_source(source, *, exact=False):
    manifest = json.loads((CONFIG / "upstream.json").read_text())
    for name, expected in manifest["files"].items():
        path = source / name
        if path.is_symlink() or not path.is_file() or digest(path) != expected:
            raise ValueError(f"Graphify source mismatch: {name}")
    if exact:
        actual = {p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file()}
        if actual != set(manifest["files"]):
            raise ValueError("Unexpected files in Graphify source cache")
    return manifest


def local_directory(path):
    for parent in [path, *path.parents]:
        if parent == ROOT:
            break
        if parent.is_symlink():
            raise ValueError("Graphify managed directory is a symbolic link")
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError("Graphify managed directory is outside project")
    path.mkdir(parents=True, exist_ok=True)
    return path


def tool_python():
    return TOOL / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def setup(source):
    manifest = verify_source(source)
    local_directory(TOOL)
    destination = TOOL / "source"
    destination.mkdir(exist_ok=True)
    for name in manifest["files"]:
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, path)
    uv = shutil.which("uv")
    if not uv:
        raise ValueError("Install uv before explicitly setting up Graphify")
    subprocess.run([uv, "venv", str(TOOL / "venv"), "--python", sys.executable], check=True)
    subprocess.run(
        [
            uv,
            "pip",
            "install",
            "--python",
            str(tool_python()),
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--no-deps",
            "-r",
            str(CONFIG / "requirements.txt"),
        ],
        check=True,
    )
    print(f"Graphify {manifest['version']}: isolated structural environment ready")


def selected_files(scopes):
    for scope in scopes:
        base = ROOT / scope
        if base.is_symlink() or not base.resolve().is_relative_to(ROOT):
            raise ValueError("Graphify scope must be inside the project")
        for path in sorted(base.rglob("*")):
            relative = path.relative_to(ROOT)
            if set(relative.parts) & {"archive", "__pycache__", ".git", ".venv"}:
                continue
            if path.suffix not in {".py", ".md"} or not path.is_file():
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(base.resolve()):
                raise ValueError("Symbolic link outside Graphify input scope")
            if path.stat().st_size > 2 * 1024 * 1024:
                raise ValueError("Graphify input file exceeds 2 MiB")
            yield path


def build(scopes):
    manifest = verify_source(TOOL / "source", exact=True)
    if not tool_python().is_file():
        raise ValueError("Run the explicit setup command first; no automatic installation")
    output = local_directory(ROOT / "build/graphify")
    with tempfile.TemporaryDirectory(prefix="run-", dir=output) as temporary:
        work = Path(temporary)
        inventory = {}
        total_bytes = 0
        for path in selected_files(scopes):
            relative = path.relative_to(ROOT)
            target = work / "corpus" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            inventory[relative.as_posix()] = digest(target)
            total_bytes += target.stat().st_size
            if len(inventory) > 2000 or total_bytes > 64 * 1024 * 1024:
                raise ValueError("Graphify input exceeds local corpus limits")
        env = {
            "PATH": os.defpath,
            "HOME": str(work / "home"),
            "USERPROFILE": str(work / "home"),
            "LANG": "C.UTF-8",
            "PYTHONPATH": str(TOOL / "source"),
            "PYTHONDONTWRITEBYTECODE": "1",
            "XDG_CACHE_HOME": str(work / "cache"),
            "XDG_CONFIG_HOME": str(work / "config"),
        }
        subprocess.run(
            [
                str(tool_python()),
                "-B",
                str(ROOT / "scripts/graphify_worker.py"),
                str(work),
                str(TOOL / "source"),
            ],
            cwd=work,
            env=env,
            stdin=subprocess.DEVNULL,
            check=True,
            timeout=180,
            close_fds=True,
        )
        graph = json.loads((work / "graph.json").read_text())
        graph["ritm"] = {
            "commit": manifest["commit"],
            "scopes": scopes,
            "input_sha256": inventory,
            "mode": "structural-only",
        }
        destination = output / "graph.json"
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=output, delete=False
        ) as stream:
            json.dump(graph, stream, ensure_ascii=False)
            staged = Path(stream.name)
        try:
            staged.replace(destination)
        finally:
            staged.unlink(missing_ok=True)
        print(
            f"Graphify: {len(inventory)} files, {len(graph.get('nodes', []))} nodes, "
            f"{len(graph.get('edges', []))} edges → {destination.relative_to(ROOT)}"
        )


def query(text):
    graph = json.loads((ROOT / "build/graphify/graph.json").read_text())
    hits = 0
    for node in graph.get("nodes", []):
        if text.casefold() in json.dumps(node, ensure_ascii=False).casefold():
            print(json.dumps(node, ensure_ascii=False))
            hits += 1
            if hits >= 20:
                break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    installer = commands.add_parser("setup")
    installer.add_argument("--source", required=True, type=Path)
    builder = commands.add_parser("build")
    builder.add_argument("--scope", action="append", choices=SCOPES)
    search = commands.add_parser("query")
    search.add_argument("text")
    args = parser.parse_args()
    try:
        if args.command == "setup":
            setup(args.source.resolve())
        elif args.command == "build":
            build(args.scope or ["src", "docs"])
        else:
            query(args.text)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
