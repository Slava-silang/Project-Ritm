"""The shared-file guard allows storage adapters but rejects silent product drift."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_desktop_variants.py"


@pytest.mark.parametrize("drift", ["none", "python", "manifest"])
def test_shared_variant_guard(tmp_path, drift):
    shared = ["src/main.py", "src/ritm/__init__.py", "src/ritm/storage/sqlite.py"]
    for folder, extra in (
        (tmp_path, "src/ritm/integrations/sync_codec.py"),
        (tmp_path / "Ritm-desktop-server", "src/ritm/integrations/sync_codec.py"),
        (tmp_path / "Ritm-Decktop", "src/ritm/storage/database_compat.py"),
    ):
        config = {
            "python": shared + [extra],
            "qml": [],
            "qml_images": [],
            "pet_fallbacks": [],
            "asset_manifests": ["assets/pet/manifest.json"],
        }
        manifest = folder / "assets/pet/manifest.json"
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text(
            json.dumps({"assets": []}, indent=4 if folder.name == "Ritm-Decktop" else None)
        )
        for name in config["python"]:
            p = folder / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# common\n")
        for name in (
            "pyproject.toml",
            "uv.lock",
            "packaging/LINUX.md",
            "pysidedeploy.spec",
            ".python-version",
            ".gitattributes",
            "scripts/build_linux.py",
            "scripts/release_inputs.py",
            "scripts/check_prepared.py",
            "scripts/install_launcher.py",
            "scripts/install_linux.py",
        ):
            p = folder / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# build\n")
        p = folder / "packaging/desktop-inputs.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(config))
    (tmp_path / "Ritm-Decktop/src/ritm/storage/sqlite.py").write_text("# local adapter\n")
    if drift == "python":
        (tmp_path / "Ritm-Decktop/src/main.py").write_text("# forgotten shared patch\n")
    if drift == "manifest":
        (tmp_path / "Ritm-Decktop/assets/pet/manifest.json").write_text(
            json.dumps({"assets": [], "changed": True})
        )
    result = subprocess.run(
        [sys.executable, "-B", str(SCRIPT), "--root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == (0 if drift == "none" else 1), result.stdout + result.stderr
    if drift == "python":
        assert "src/main.py" in result.stderr
    if drift == "manifest":
        assert "assets/pet/manifest.json" in result.stderr
