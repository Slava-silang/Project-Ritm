"""Restricted child for Graphify's structural Python/Markdown API, not its CLI."""

import argparse
import json
import os
import socket
import subprocess
import sys
from pathlib import Path


def install_guard(workspace, source):
    read_roots = [workspace, source, Path(sys.prefix).resolve(), Path(sys.base_prefix).resolve()]

    def inside(path, roots):
        path = Path(os.fsdecode(path)).resolve()
        return any(path.is_relative_to(root) for root in roots)

    def guard(event, args):
        if event.startswith(("socket.", "subprocess.", "os.exec", "os.spawn")) or event in {
            "os.system",
            "os.fork",
            "os.forkpty",
            "pty.spawn",
        }:
            raise PermissionError("Graphify: network and subprocesses are disabled")
        if event == "open" and not isinstance(args[0], int):
            _, mode, flags = args
            write = (mode and any(c in mode for c in "wax+")) or flags & (
                os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
            )
            if not inside(args[0], [workspace] if write else read_roots):
                raise PermissionError("Graphify: file outside permitted roots")
        elif event in {"os.listdir", "os.scandir"}:
            if args[0] is not None and not isinstance(args[0], int):
                if not inside(args[0], read_roots):
                    raise PermissionError("Graphify: directory outside permitted roots")
        elif event in {"os.remove", "os.rmdir", "os.mkdir", "os.chmod", "os.utime"}:
            if not inside(args[0], [workspace]):
                raise PermissionError("Graphify: mutation outside workspace")
        elif event in {"os.rename", "os.link", "os.symlink"}:
            if not all(inside(p, [workspace]) for p in args[:2]):
                raise PermissionError("Graphify: mutation outside workspace")

    sys.addaudithook(guard)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    workspace, source = args.workspace.resolve(), args.source.resolve()
    os.chdir(workspace)
    install_guard(workspace, source)
    if args.self_test:
        attempts = [
            lambda: socket.socket(),
            lambda: subprocess.run([sys.executable, "--version"], check=True),
            lambda: (workspace.parent / "outside.txt").write_text("must not be written"),
            lambda: (workspace.parent / "private.txt").read_text(),
        ]
        for action in attempts:
            try:
                action()
            except PermissionError:
                continue
            raise AssertionError("Guard did not deny operation")
        print("Graphify guards: network/process/outside read/write denied")
        return
    if any(name.endswith(("_API_KEY", "_TOKEN", "_SECRET")) for name in os.environ):
        raise PermissionError("Graphify child must not inherit credentials")
    # Imports are lazy upstream. Never import cli, llm, hooks, serve or install paths.
    sys.path.insert(0, str(source))
    from graphify.extract import extract

    corpus = workspace / "corpus"
    paths = sorted(p for p in corpus.rglob("*") if p.suffix in {".py", ".md"})
    result = extract(paths, root=corpus, cache_root=workspace, parallel=False)
    if result.get("errors"):
        raise ValueError("Graphify reported extraction errors")
    (workspace / "graph.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
