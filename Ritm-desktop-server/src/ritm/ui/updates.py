"""Non-blocking public release check. Never downloads or executes program code."""

import json
import re

from PySide6.QtCore import Property, QObject, QSettings, QTimer, QUrl, Signal, Slot
from PySide6.QtGui import QDesktopServices
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest

from ritm import __version__

REPOSITORY = "Slava-silang/Ritm-Decktop"
RELEASES_URL = f"https://github.com/{REPOSITORY}/releases"
API_URL = f"https://api.github.com/repos/{REPOSITORY}/releases/latest"
MAX_RESPONSE = 256 * 1024


def version_tuple(value):
    if type(value) is not str or not re.fullmatch(
        r"v?(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", value
    ):
        raise ValueError("Нужна стабильная версия vX.Y.Z")
    if len(value) > 40:
        raise ValueError("Слишком длинная версия")
    return tuple(int(part) for part in value.removeprefix("v").split("."))


def newer_release(data, current=__version__):
    if (
        type(data) is not dict
        or data.get("draft") is not False
        or data.get("prerelease") is not False
    ):
        return None
    tag = data.get("tag_name")
    try:
        newer = version_tuple(tag) > version_tuple(current)
    except ValueError:
        return None
    if not newer:
        return None
    # Construct the URL ourselves: neither release notes nor JSON supply executable links.
    return {"version": tag.removeprefix("v"), "url": f"{RELEASES_URL}/tag/{tag}"}


class UpdateController(QObject):
    changed = Signal()
    offered = Signal()

    def __init__(self, profile, *, current=__version__, manager=None, opener=None):
        super().__init__()
        self._current = current
        self._settings = QSettings(str(profile / "updates.ini"), QSettings.Format.IniFormat)
        self._manager = manager or QNetworkAccessManager(self)
        self._opener = opener or QDesktopServices.openUrl
        self._reply = None
        self._buffer = bytearray()
        self._release = None
        self._started = False
        self._closed = False
        self._timeout = QTimer(self)
        self._timeout.setSingleShot(True)
        self._timeout.timeout.connect(self._abort)

    @Property(str, notify=changed)
    def version(self):
        return self._release["version"] if self._release else ""

    @Slot()
    def start(self):
        if self._started or self._closed:
            return
        self._started = True
        request = QNetworkRequest(QUrl(API_URL))
        request.setRawHeader(b"Accept", b"application/vnd.github+json")
        request.setRawHeader(b"User-Agent", b"Ritm-Desktop-Update-Checker")
        request.setAttribute(
            QNetworkRequest.Attribute.RedirectPolicyAttribute,
            QNetworkRequest.RedirectPolicy.ManualRedirectPolicy,
        )
        request.setTransferTimeout(8000)
        self._reply = self._manager.get(request)
        self._reply.setReadBufferSize(MAX_RESPONSE + 1)
        self._reply.readyRead.connect(self._read)
        self._reply.finished.connect(self._finished)
        self._timeout.start(10000)

    def _abort(self):
        if self._reply is not None:
            self._reply.abort()

    def _read(self, abort=True):
        if self._reply is None:
            return
        remaining = MAX_RESPONSE - len(self._buffer)
        chunk = bytes(self._reply.read(remaining + 1))
        self._buffer.extend(chunk)
        if len(self._buffer) > MAX_RESPONSE and abort:
            self._abort()

    def _finished(self):
        reply = self._reply
        if reply is None:
            return
        self._timeout.stop()
        self._read(False)
        self._reply = None
        try:
            if (
                self._closed
                or reply.error() != QNetworkReply.NetworkError.NoError
                or reply.attribute(QNetworkRequest.Attribute.HttpStatusCodeAttribute) != 200
                or len(self._buffer) > MAX_RESPONSE
            ):
                return
            try:
                data = json.loads(self._buffer)
                release = newer_release(data, self._current)
            except (ValueError, UnicodeError, RecursionError):
                return
            if release and release["version"] != self._settings.value("skippedVersion", ""):
                self._release = release
                self.changed.emit()
                self.offered.emit()
        finally:
            self._buffer.clear()
            reply.deleteLater()

    @Slot(result=bool)
    def openRelease(self):
        if self._release and not self._closed:
            return bool(self._opener(QUrl(self._release["url"])))
        return False

    @Slot()
    def skipVersion(self):
        if self._release:
            self._settings.setValue("skippedVersion", self._release["version"])
            self._settings.sync()

    def close(self):
        self._closed = True
        self._timeout.stop()
        self._abort()
