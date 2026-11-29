"""Actual QML dialog with injected release, no network or browser."""

import sys
from pathlib import Path

from gui_support import GuiHarness
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuickControls2 import QQuickStyle

from ritm.app import load_window
from ritm.ui.tasks import TaskController
from ritm.ui.updates import UpdateController, newer_release

QQuickStyle.setStyle("Basic")
app = QGuiApplication([])
profile = Path(sys.argv[1])
controller = TaskController(profile, automatic_backup=False)
opened = []
updates = UpdateController(profile, opener=lambda url: opened.append(url.toString()) or True)
engine = load_window(controller, updates=updates)
window = engine.rootObjects()[0]
gui = GuiHarness(app, window, controller)
try:
    gui.idle()
    updates._release = newer_release({"tag_name": "v0.2.0", "draft": False, "prerelease": False})
    updates.changed.emit()
    updates.offered.emit()
    gui.wait_for(lambda: gui.item("updateDialog").property("visible"))
    gui.click("postponeUpdate")
    gui.wait_for(lambda: not gui.item("updateDialog").property("visible"))
    assert not opened
    updates.offered.emit()
    gui.click("skipUpdateVersion")
    assert updates._settings.value("skippedVersion") == "0.2.0"
    updates.offered.emit()
    gui.click("openUpdateRelease")
    assert opened == ["https://github.com/Slava-silang/Ritm-Decktop/releases/tag/v0.2.0"]
    gui.wait_for(lambda: not gui.item("updateDialog").property("visible"))
finally:
    updates.close()
    controller.close()
    window.close()
    engine = None
