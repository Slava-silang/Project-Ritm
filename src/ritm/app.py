"""Точка входа и загрузка начального QML-окна."""

import argparse
import hashlib
import os
import signal
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from PySide6.QtCore import QLockFile, QStandardPaths, QTimer, QUrl
from PySide6.QtGui import QIcon
from PySide6.QtNetwork import QLocalServer, QLocalSocket
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtWidgets import QApplication

from ritm import __version__
from ritm.ui.tasks import TaskController


def activation_name(profile):
    identity = os.path.normcase(str(profile.resolve()))
    return "ritm-" + hashlib.sha256(os.fsencode(identity)).hexdigest()[:32]


def activate_running_session(name):
    deadline = monotonic() + 1
    while monotonic() < deadline:
        socket = QLocalSocket()
        socket.connectToServer(name)
        if socket.waitForConnected(100):
            socket.disconnectFromServer()
            return True
        sleep(0.05)
    return False


def listen_for_activation(name, show_window, parent):
    server = QLocalServer(parent)
    server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)
    # Only the holder of the profile lock starts the listener.
    QLocalServer.removeServer(name)
    if not server.listen(name):
        print("Не удалось включить повторное открытие окна «Ритма».", file=sys.stderr)
        return server

    def activate():
        while server.hasPendingConnections():
            socket = server.nextPendingConnection()
            socket.abort()
            socket.deleteLater()
        show_window()

    server.newConnection.connect(activate)
    return server


def load_window(
    controller: TaskController,
    desktop=None,
    assistant=None,
    connection=None,
    planner=None,
    companion=None,
    updates=None,
) -> QQmlApplicationEngine:
    """Загрузить ресурсы установленного пакета независимо от рабочей папки."""
    engine = QQmlApplicationEngine()
    engine.setInitialProperties(
        {
            "backend": controller,
            "desktop": desktop,
            "assistant": assistant,
            "connection": connection,
            "planner": planner,
            "companion": companion,
            "updates": updates,
        }
    )
    qml_path = Path(__file__).resolve().parent / "qml" / "Main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_path)))
    if not engine.rootObjects():
        raise RuntimeError("Не удалось открыть окно «Ритма». Проверьте установку приложения.")
    return engine


def main() -> int:
    parser = argparse.ArgumentParser(description="Ритм — задачи и время в своём темпе.")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument(
        "--smoke-test",
        action="store_true",
        help="Открыть окно и автоматически закрыть его для проверки запуска.",
    )
    parser.add_argument("--profile", type=Path, help="Отдельная папка данных для проверки.")
    parser.add_argument("--start-hidden", action="store_true", help="Скрыть окно при наличии трея.")
    parser.add_argument(
        "--no-update-check", action="store_true", help="Запустить без проверки обновлений."
    )
    parser.add_argument("--extract-text", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.extract_text is not None:
        from ritm.integrations.file_text import worker_main

        return worker_main(args.extract_text)

    if sys.platform == "win32":
        from ritm.platform.windows_runtime import register_process

        register_process()
    QQuickStyle.setStyle("Basic")
    app = QApplication(sys.argv[:1])
    app.setOrganizationName("ProjectRitm")
    app.setApplicationName("Ritm")
    app.setApplicationDisplayName("Ритм")
    app.setDesktopFileName("org.projectritm.Ritm")
    icon = QIcon.fromTheme("org.projectritm.Ritm")
    if icon.isNull() and sys.platform == "linux":
        data_home = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.GenericDataLocation
        )
        icon = QIcon(str(Path(data_home) / "icons/hicolor/scalable/apps/org.projectritm.Ritm.svg"))
    app.setWindowIcon(icon)
    app.setApplicationVersion(__version__)
    if sys.platform == "win32":
        icon = Path(__file__).resolve().parent / "assets" / "ritm.ico"
        if icon.is_file():
            app.setWindowIcon(QIcon(str(icon)))

    temporary = (
        TemporaryDirectory(prefix="ritm-smoke-") if args.smoke_test and not args.profile else None
    )
    profile = args.profile or Path(
        temporary.name
        if temporary
        else QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppDataLocation)
    )
    try:
        profile.mkdir(parents=True, exist_ok=True)
    except OSError:
        print("Не удалось открыть папку профиля «Ритма».", file=sys.stderr)
        return 1
    lock = QLockFile(str(profile / "ritm.lock"))
    lock.setStaleLockTime(0)
    if not lock.tryLock(0):
        if lock.error() == QLockFile.LockError.LockFailedError and activate_running_session(
            activation_name(profile)
        ):
            return 0
        print("Профиль «Ритма» уже открыт или недоступен для записи.", file=sys.stderr)
        return 1
    if sys.platform == "win32" and "__compiled__" in globals():
        from ritm.platform.windows_runtime import check_profile_schema

        try:
            check_profile_schema(profile)
        except (OSError, ValueError) as error:
            lock.unlock()
            if args.smoke_test:
                print(error, file=sys.stderr)
            else:
                from PySide6.QtWidgets import QMessageBox

                QMessageBox.critical(None, "Ритм", str(error))
            return 3
    controller = TaskController(profile, automatic_backup=not args.smoke_test)
    previous = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}
    for sig in previous:
        signal.signal(sig, lambda *_: QTimer.singleShot(0, app.quit))
    heartbeat = QTimer()
    heartbeat.timeout.connect(lambda: None)
    heartbeat.start(100)
    engine = None
    power = None
    desktop = None
    assistant = None
    connection = None
    planner = None
    companion = None
    updates = None
    activation = None
    try:
        if not args.smoke_test:
            from ritm.platform.desktop import DesktopIntegration

            command = (
                [str(Path(sys.argv[0]).resolve())]
                if "__compiled__" in globals()
                else [str(Path(sys.executable).absolute()), "-m", "ritm"]
            )
            command += ["--profile", str(profile.resolve())]
            desktop = DesktopIntegration(
                app,
                profile,
                Path(
                    QStandardPaths.writableLocation(
                        QStandardPaths.StandardLocation.GenericConfigLocation
                    )
                ),
                command,
                supported=sys.platform.startswith("linux"),
            )
        if not args.smoke_test:
            from ritm.ui.assistant import AssistantController

            assistant = AssistantController(profile)
            from ritm.ui.connection import ConnectionController

            connection = ConnectionController(profile, assistant)
            from ritm.ui.planning import PlanningController

            planner = PlanningController(profile, assistant)
        if not args.smoke_test:
            from ritm.platform.companion import CompanionController

            companion = CompanionController(profile, controller, open_main=desktop.showWindow)
        if not args.smoke_test and not args.no_update_check:
            from ritm.ui.updates import UpdateController

            updates = UpdateController(profile)
        engine = load_window(
            controller, desktop, assistant, connection, planner, companion, updates
        )
        if updates is not None:
            QTimer.singleShot(1200, updates.start)
        if desktop is not None:
            desktop.attach(engine.rootObjects()[0], args.start_hidden)
            activation = listen_for_activation(activation_name(profile), desktop.showWindow, app)
        if sys.platform.startswith("linux") and not args.smoke_test:
            from ritm.platform.power import LinuxPowerMonitor

            power = LinuxPowerMonitor(controller)
        if args.smoke_test:
            QTimer.singleShot(800, engine.rootObjects()[0].close)
        return app.exec()
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1
    finally:
        if activation is not None:
            activation.close()
        if updates is not None:
            updates.close()
        if companion is not None:
            companion.close()
        if planner is not None:
            planner.close()
        if connection is not None:
            connection.close()
        if assistant is not None:
            assistant.close()
        if desktop is not None:
            desktop.close()
        if power is not None:
            power.close()
        controller.close()
        engine = None
        lock.unlock()
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        if temporary:
            temporary.cleanup()
