"""Проверка установленной точки входа и QML из другой рабочей папки."""

import os
import subprocess
import sys
import sysconfig
from pathlib import Path

import pytest


@pytest.mark.parametrize("entrypoint", ["console", "module"])
def test_startup_from_another_directory(tmp_path: Path, entrypoint: str) -> None:
    working_directory = tmp_path / "другая папка"
    working_directory.mkdir()
    environment = os.environ.copy()
    environment.update(
        QT_QPA_PLATFORM="offscreen",
        QSG_RHI_BACKEND="software",
        XDG_CONFIG_HOME=str(tmp_path / "config"),
        XDG_DATA_HOME=str(tmp_path / "data"),
        XDG_CACHE_HOME=str(tmp_path / "cache"),
    )
    command = (
        [str(Path(sysconfig.get_path("scripts")) / ("ritm.exe" if os.name == "nt" else "ritm"))]
        if entrypoint == "console"
        else [sys.executable, "-m", "ritm"]
    )
    result = subprocess.run(
        [*command, "--smoke-test"],
        cwd=working_directory,
        env=environment,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "failed to load" not in result.stderr.lower(), result.stderr
    assert "ReferenceError" not in result.stderr, result.stderr
    assert "TypeError" not in result.stderr, result.stderr


def test_second_launch_raises_existing_window(tmp_path):
    profile = tmp_path / "профиль"
    ready = tmp_path / "ready"
    shown = tmp_path / "shown"
    env = {
        **os.environ,
        "QT_QPA_PLATFORM": "offscreen",
        "QT_QUICK_BACKEND": "software",
        "XDG_DATA_HOME": str(tmp_path / "data"),
        "XDG_CONFIG_HOME": str(tmp_path / "config"),
        "XDG_CACHE_HOME": str(tmp_path / "cache"),
    }
    # Observe the actual callback in the first process without a desktop session.
    probe = """
import sys
from pathlib import Path
from ritm import app
from ritm.platform.desktop import DesktopIntegration

ready, shown = map(Path, sys.argv[1:3])
original_listen = app.listen_for_activation
original_show = DesktopIntegration.showWindow

def listen(*args):
    server = original_listen(*args)
    assert server.isListening()
    ready.touch()
    return server

def show(self):
    original_show(self)
    shown.touch()

app.listen_for_activation = listen
DesktopIntegration.showWindow = show
sys.argv = sys.argv[2:]
raise SystemExit(app.main())
"""
    args = ["--profile", str(profile), "--no-update-check"]
    from time import monotonic, sleep

    def wait_for(path, process):
        deadline = monotonic() + 10
        while not path.exists() and process.poll() is None and monotonic() < deadline:
            sleep(0.05)
        assert path.exists(), f"Missing {path.name}; exit={process.poll()}"

    with subprocess.Popen(
        [sys.executable, "-c", probe, str(ready), str(shown), *args], env=env
    ) as primary:
        try:
            wait_for(ready, primary)
            shown.unlink(missing_ok=True)
            duplicate = subprocess.run(
                [sys.executable, "-m", "ritm", *args],
                env=env,
                capture_output=True,
                text=True,
                timeout=15,
            )
            assert duplicate.returncode == 0, duplicate.stderr
            wait_for(shown, primary)
            assert primary.poll() is None
        finally:
            primary.terminate()
            try:
                primary.wait(timeout=10)
            except subprocess.TimeoutExpired:
                primary.kill()
                primary.wait()
