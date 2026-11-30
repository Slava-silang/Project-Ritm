import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "launcher", Path(__file__).resolve().parents[1] / "scripts/install_launcher.py"
)
launcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(launcher)


@pytest.fixture
def bundle(tmp_path):
    folder = tmp_path / "Ритм с пробелами"
    folder.mkdir()
    executable = folder / "ritm.bin"
    executable.write_text("test executable, never executed")
    executable.chmod(0o755)
    return folder


def test_register_retarget_and_remove_preserves_profile(tmp_path, bundle):
    data = tmp_path / "data"
    profile = data / "ProjectRitm/Ritm/tasks.sqlite3"
    profile.parent.mkdir(parents=True)
    profile.write_bytes(b"profile must stay identical")
    entry = launcher.register(bundle, data)
    assert f'Exec="{bundle}/ritm.bin"' in entry.read_text()
    assert "StartupWMClass=Ritm" in entry.read_text()
    assert "Terminal=false" in entry.read_text()
    other = tmp_path / "new release"
    other.mkdir()
    (other / "ritm.bin").write_bytes((bundle / "ritm.bin").read_bytes())
    (other / "ritm.bin").chmod(0o755)
    launcher.register(other, data)
    assert str(other) in entry.read_text()
    launcher.register(None, data, remove=True)
    assert not entry.exists()
    assert (bundle / "ritm.bin").is_file() and (other / "ritm.bin").is_file()
    assert profile.read_bytes() == b"profile must stay identical"


def test_failed_write_restores_old_launcher(tmp_path, bundle, monkeypatch):
    data = tmp_path / "data"
    entry = launcher.register(bundle, data)
    before = entry.read_bytes()
    write = launcher.atomic_write
    failed = False

    def fail_once(path, content):
        nonlocal failed
        if path == entry and not failed:
            failed = True
            raise OSError("disk full")
        write(path, content)

    monkeypatch.setattr(launcher, "atomic_write", fail_once)
    with pytest.raises(OSError):
        launcher.register(bundle, data)
    assert entry.read_bytes() == before


def test_reject_invalid_bundle_and_foreign_launcher(tmp_path, bundle):
    data = tmp_path / "data"
    with pytest.raises(ValueError):
        launcher.register(tmp_path / "missing", data)
    entry = data / "applications" / f"{launcher.APP_ID}.desktop"
    entry.parent.mkdir(parents=True)
    entry.write_text("foreign file")
    for remove in (False, True):
        with pytest.raises(ValueError):
            launcher.register(bundle, data, remove=remove)
    assert entry.read_text() == "foreign file"


def test_exec_escaping():
    assert (
        launcher.exec_value('/tmp/a "$`\\%/ritm.bin')
        == '"/tmp/a \\\\"\\\\$\\\\`\\\\\\\\%%/ritm.bin"'
    )
    for value in ("/tmp/a=b", "/tmp/line\nbreak"):
        with pytest.raises(ValueError):
            launcher.exec_value(value)
