"""Compiler allowlist, immutable snapshot and output checks without running Nuitka."""

import configparser
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
# Build tools are deliberately outside the shipped ritm package.
spec = importlib.util.spec_from_file_location("release_inputs", SCRIPTS / "release_inputs.py")
inputs = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = inputs
spec.loader.exec_module(inputs)
spec = importlib.util.spec_from_file_location("build_linux", SCRIPTS / "build_linux.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


@pytest.fixture
def tree(tmp_path):
    files = {
        "src/main.py": "print(1)",
        "src/ritm/__init__.py": '__version__ = "0.1.0"',
        "src/ritm/qml/Main.qml": "import QtQuick",
        "src/ritm/qml/jungle/a.png": "image",
        "assets/pets/cat.jpg": "fallback",
        "assets/garden/p/manifest.json": json.dumps({"assets": [{"file": "sprites/a.png"}]}),
        "assets/garden/p/sprites/a.png": "plant",
        "assets/pet/manifest.json": json.dumps(
            {
                "clips": {"idle": {"frames": [{"file": "frames/001.png"}]}},
                "static_frames": {"idle": "frames/001.png"},
            }
        ),
        "assets/pet/frames/001.png": "pet",
    }
    for name, text in files.items():
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    config = {
        "python": ["src/main.py", "src/ritm/__init__.py"],
        "qml": ["src/ritm/qml/Main.qml"],
        "qml_images": ["src/ritm/qml/jungle/a.png"],
        "pet_fallbacks": ["assets/pets/cat.jpg"],
        "asset_manifests": ["assets/garden/p/manifest.json", "assets/pet/manifest.json"],
    }
    return tmp_path, config


def frozen(tmp_path, files):
    folder = tmp_path / "pending"
    folder.mkdir()
    for name, data in files.items():
        p = folder / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    report = {
        "format": 1,
        "version": "0.1.0",
        "files": {
            name: {
                "sha256": inputs.digest(folder / name),
                "size": len(data),
                "executable": bool((folder / name).stat().st_mode & 0o111),
            }
            for name, data in files.items()
        },
    }
    raw = json.dumps(report)
    (folder / "inputs.json").write_text(raw)
    target = tmp_path / ("input-" + hashlib.sha256(raw.encode()).hexdigest()[:12])
    folder.rename(target)
    return target


def test_only_explicit_code_and_manifest_referenced_assets_are_selected(tree):
    root, config = tree
    (root / "assets/pet/frames/private.png").write_text("not referenced")
    (root / "assets/pet/frames/private.sqlite3").write_text("private")
    (root / "src/ritm/.env").write_text("never ship")
    selected = inputs.selected_files(root, config)
    assert len(selected) == 9
    assert "src/ritm/assets/pet/frames/001.png" in selected
    assert not any("private" in path or ".env" in path for path in selected)


@pytest.mark.parametrize("relative", ["src/extra.py", "src/ritm/qml/Extra.qml"])
def test_new_runtime_files_require_allowlist_update(tree, relative):
    root, config = tree
    (root / relative).write_text("new input")
    with pytest.raises(ValueError, match="allowlist"):
        inputs.selected_files(root, config)


def test_missing_resource_stops_preparation(tree):
    root, config = tree
    (root / "assets/pet/frames/001.png").unlink()
    with pytest.raises(ValueError, match="Нет входного"):
        inputs.selected_files(root, config)


@pytest.mark.parametrize(
    "path",
    [
        "../outside.py",
        "src/../file.py",
        "/tmp/file.py",
        "src//main.py",
        "src\\main.py",
        "server/main.py",
    ],
)
def test_unsafe_paths_rejected(tree, path):
    with pytest.raises(ValueError):
        inputs.safe_file(tree[0], path)


def test_symlinks_rejected_even_if_internal(tree):
    root, _ = tree
    (root / "src/link.py").symlink_to(root / "src/main.py")
    with pytest.raises(ValueError, match="ссылка"):
        inputs.safe_file(root, "src/link.py")


def test_manifest_cannot_reach_other_asset_pack(tree):
    root, config = tree
    (root / "assets/pet/manifest.json").write_text(
        json.dumps(
            {
                "clips": {"idle": {"frames": [{"file": "frames/../../garden/p/sprites/a.png"}]}},
                "static_frames": {},
            }
        )
    )
    with pytest.raises(ValueError):
        inputs.selected_files(root, config)


@pytest.mark.parametrize("operation", ["change", "extra", "missing", "manifest", "mode"])
def test_modified_snapshot_is_rejected(tmp_path, operation):
    folder = frozen(tmp_path, {"src/main.py": b"code"})
    if operation == "change":
        (folder / "src/main.py").write_text("changed")
    if operation == "extra":
        (folder / "private.db").write_bytes(b"private")
    if operation == "missing":
        (folder / "src/main.py").unlink()
    if operation == "manifest":
        (folder / "inputs.json").write_text("{}")
    if operation == "mode":
        (folder / "src/main.py").chmod(0o755)
    with pytest.raises(ValueError):
        inputs.verify(folder)


def test_vendor_executable_and_data_are_copied_and_checked(tmp_path):
    files = {
        "src/ritm/qml/Main.qml": b"QML",
        "src/ritm/assets/pet/manifest.json": b"{}",
        "vendor/copilot/bin/copilot": b"EXECUTABLE",
        "vendor/copilot/bin/VERSION": b"version",
        "THIRD_PARTY/sdk/LICENSE": b"license",
    }
    folder = frozen(tmp_path, files)
    output = tmp_path / "output"
    for rel, data in files.items():
        if rel.startswith("src/"):
            p = output / rel.removeprefix("src/")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    builder.finalize_payload(folder, output)
    assert (output / "copilot/bin/copilot").read_bytes() == b"EXECUTABLE"
    assert (output / "THIRD_PARTY/sdk/LICENSE").read_bytes() == b"license"
    (output / "ritm/qml/Main.qml").write_bytes(b"wrong")
    with pytest.raises(ValueError, match="ресурс"):
        builder.finalize_payload(folder, output)


@pytest.mark.parametrize(
    "name",
    [
        "tests/test.py",
        "auth.json",
        "tokens.json",
        ".env",
        "tasks.sqlite3-wal",
        "private.PEM",
        "backend/service.bin",
        "lib/secret.py",
    ],
)
def test_output_rejects_development_or_profile_files(tmp_path, name):
    folder = frozen(
        tmp_path, {"THIRD_PARTY/LICENSE": b"license", "vendor/copilot/bin/copilot": b"cli"}
    )
    output = tmp_path / "output"
    p = output / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("not runtime")
    with pytest.raises(ValueError):
        builder.finalize_payload(folder, output)


def test_current_config_covers_all_app_qml_and_network():
    root = SCRIPTS.parent
    plan = json.loads((root / "packaging/desktop-inputs.json").read_text())
    selected = inputs.selected_files(root, plan)
    assert len(plan["qml"]) == 34
    assert all("src/ritm/" + path in selected for path in plan["asset_manifests"])
    config = configparser.ConfigParser()
    config.read(root / "pysidedeploy.spec")
    assert set(config["qt"]["qml_files"].split(",")) == set(plan["qml"])
    assert "Network" in config["qt"]["modules"].split(",")
    assert inputs.source_version(root) == "0.1.0"


def test_dependency_or_platform_drift_cannot_compile(monkeypatch):
    import platform

    report = {
        "target": f"{sys.platform}-{platform.machine()}",
        "python": platform.python_version(),
        "dependencies": {"synthetic": "1"},
        "tools": {},
    }
    monkeypatch.setattr(builder, "version", lambda name: "2")
    with pytest.raises(ValueError, match="версия"):
        builder.verify_environment(report)
    report["target"] = "wrong"
    with pytest.raises(ValueError, match="платформ"):
        builder.verify_environment(report)


@pytest.mark.skipif(sys.platform != "linux", reason="Linux builder")
@pytest.mark.parametrize("mode", ["compile", "dry", "prepare", "failure", "bad_resource"])
def test_build_pipeline_uses_checked_inputs_and_keeps_old_release(tmp_path, monkeypatch, mode):
    import platform
    import subprocess

    root = tmp_path / "project"
    root.mkdir()
    old = root / "dist/ritm-linux-x86_64"
    old.mkdir(parents=True)
    (old / "keep").write_text("old release")
    prepared = frozen(
        tmp_path,
        {
            "src/main.py": b"pass",
            "src/ritm/qml/Main.qml": b"QML",
            "vendor/copilot/bin/copilot": b"cli",
            "THIRD_PARTY/LICENSE": b"license",
            "build-info/scripts/install_launcher.py": b"# launcher helper",
            "build-info/scripts/install_linux.py": b"# installer helper",
            "pysidedeploy.spec": b"[app]\nproject_dir=.\n[qt]\n[nuitka]\n",
        },
    )
    # Enrich the synthetic fixture with the same build metadata the real producer writes.
    report = json.loads((prepared / "inputs.json").read_text())
    report.update(
        target=f"{sys.platform}-{platform.machine()}",
        python=platform.python_version(),
        dependencies={},
        tools={},
    )
    raw = json.dumps(report)
    (prepared / "inputs.json").write_text(raw)
    renamed = tmp_path / ("input-" + hashlib.sha256(raw.encode()).hexdigest()[:12])
    prepared.rename(renamed)
    prepared = renamed
    monkeypatch.setattr(builder, "__file__", str(root / "scripts/build_linux.py"))
    calls = []

    def run(command, **kwargs):
        calls.append(command)
        if "--no-install" in command:
            if mode == "failure":
                raise subprocess.CalledProcessError(1, command)
            if "--dry-run" not in command:
                output = kwargs["cwd"] / "output/ritm.dist"
                (output / "ritm/qml").mkdir(parents=True)
                (output / "ritm.bin").write_bytes(b"compiled")
                (output / "ritm/qml/Main.qml").write_bytes(
                    b"wrong" if mode == "bad_resource" else b"QML"
                )
        else:
            assert "--smoke-test" in command
            assert kwargs["env"]["XDG_DATA_HOME"].startswith("/tmp/")
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(builder.subprocess, "run", run)
    if mode == "failure":
        with pytest.raises(subprocess.CalledProcessError):
            builder.main(["--prepared", str(prepared)])
    elif mode == "bad_resource":
        with pytest.raises(ValueError, match="ресурс"):
            builder.main(["--prepared", str(prepared)])
    else:
        flags = ["--dry-run"] if mode == "dry" else ["--prepare-only"] if mode == "prepare" else []
        assert builder.main(["--prepared", str(prepared)] + flags) == 0
    assert (old / "keep").read_text() == "old release"
    inputs.verify(prepared)
    if mode == "compile":
        assert len(calls) == 2
        candidates = [p for p in (root / "dist").iterdir() if p.is_dir() and p != old]
        assert len(candidates) == 1
        assert (candidates[0] / "bundle-manifest.json").is_file()
        assert (candidates[0] / "install_launcher.py").read_bytes() == b"# launcher helper"
        assert (candidates[0] / "install_linux.py").read_bytes() == b"# installer helper"
        assert len(list((root / "dist").glob("*.tar.gz.sha256"))) == 1
    else:
        assert len(calls) == (0 if mode == "prepare" else 1)
        assert not list((root / "dist").glob("*.tar.gz"))


def test_prepared_metadata_does_not_force_unused_build_dependencies(tmp_path):
    """Nuitka rejects pycparser metadata when only compiled CFFI is reachable."""
    import shlex

    root = SCRIPTS.parent
    prepared = inputs.prepare(root, tmp_path / "prepared")
    config = configparser.ConfigParser()
    config.read(prepared / "pysidedeploy.spec")
    assert "platforminputcontexts" in config["qt"]["plugins"].split(",")
    flags = shlex.split(config["nuitka"]["extra_args"])
    metadata = [flag for flag in flags if flag.startswith("--include-distribution-metadata=")]
    assert metadata == ["--include-distribution-metadata=github-copilot-sdk"]
    assert "--include-package=copilot" in flags
    # The full dependency inventory still belongs in provenance, not compiler flags.
    assert "pycparser" in inputs.verify(prepared)["dependencies"]


def test_schema_metadata_reads_constants_without_executing_modules(tmp_path):
    folder = tmp_path / "src/ritm/storage"
    folder.mkdir(parents=True)
    (folder / "sqlite.py").write_text('SCHEMA_VERSION = 25\nraise RuntimeError("not executed")\n')
    (folder / "garden.py").write_text("SCHEMA_VERSION = 7\n")
    assert inputs.schema_versions(tmp_path) == {"tasks": 25, "garden": 7}
    (folder / "garden.py").write_text("SCHEMA_VERSION = True\n")
    with pytest.raises(ValueError):
        inputs.schema_versions(tmp_path)
