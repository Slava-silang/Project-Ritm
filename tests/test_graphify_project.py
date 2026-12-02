"""Boundaries of the optional local developer integration, not the app runtime."""

import hashlib
import importlib.util
import json
import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "graphify_project", ROOT / "scripts/graphify_project.py"
)
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def test_input_scope_excludes_profiles_archives_and_external_symlinks(tmp_path, monkeypatch):
    monkeypatch.setattr(tool, "ROOT", tmp_path)
    for name in ("src/code.py", "docs/guide.md", "docs/archive/old.md", ".aws/key.md"):
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("fixture")
    (tmp_path / "tasks.sqlite3").write_bytes(b"profile must not be read")
    assert {p.relative_to(tmp_path).as_posix() for p in tool.selected_files(["src", "docs"])} == {
        "src/code.py",
        "docs/guide.md",
    }
    outside = tmp_path / "src/link.py"
    outside.symlink_to(tmp_path / ".aws/key.md")
    with pytest.raises(ValueError, match="Symbolic link"):
        list(tool.selected_files(["src"]))


def test_changed_or_extra_vendor_source_is_rejected(tmp_path, monkeypatch):
    source = tmp_path / "vendor"
    source.mkdir()
    config = tmp_path / "config"
    config.mkdir()
    (source / "module.py").write_bytes(b"original")
    (config / "upstream.json").write_text(
        json.dumps(
            {
                "files": {"module.py": hashlib.sha256(b"original").hexdigest()},
            }
        )
    )
    monkeypatch.setattr(tool, "CONFIG", config)
    tool.verify_source(source, exact=True)
    (source / "extra.py").write_text("unreviewed")
    with pytest.raises(ValueError, match="Unexpected files"):
        tool.verify_source(source, exact=True)
    (source / "extra.py").unlink()
    (source / "module.py").write_text("changed")
    with pytest.raises(ValueError, match="source mismatch"):
        tool.verify_source(source)


def run_worker(tmp_path, *extra):
    python = tool.tool_python()
    if not python.exists():
        pytest.skip("optional pinned Graphify environment not set up")
    env = {
        "PATH": os.defpath,
        "HOME": str(tmp_path / "home"),
        "PYTHONPATH": str(tool.TOOL / "source"),
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    return subprocess.run(
        [
            str(python),
            "-B",
            str(ROOT / "scripts/graphify_worker.py"),
            str(tmp_path),
            str(tool.TOOL / "source"),
            *extra,
        ],
        env=env,
        capture_output=True,
        text=True,
        timeout=40,
    )


def test_child_denies_network_processes_and_outside_files(tmp_path):
    (tmp_path.parent / "private.txt").write_text("isolated test fixture")
    result = run_worker(tmp_path, "--self-test")
    assert result.returncode == 0, result.stderr
    assert "outside read/write denied" in result.stdout
    assert not (tmp_path.parent / "outside.txt").exists()


def test_real_graphify_parses_without_executing_application_code(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    marker = tmp_path / "executed.txt"
    (corpus / "example.py").write_text(
        f"from pathlib import Path\nPath({str(marker)!r}).write_text('executed')\n"
        "def example_function():\n    return 42\n"
    )
    (corpus / "guide.md").write_text("# Guide\n[Code](example.py)\n")
    result = run_worker(tmp_path)
    assert result.returncode == 0, result.stderr
    graph = json.loads((tmp_path / "graph.json").read_text())
    assert any(n.get("label") == "example_function()" for n in graph["nodes"])
    assert graph["edges"]
    assert not marker.exists()
