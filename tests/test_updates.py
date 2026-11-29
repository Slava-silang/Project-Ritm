"""Public release discovery with fake network; no GitHub credentials or live calls."""

import json

import pytest
from PySide6.QtCore import QCoreApplication, QObject, Signal
from PySide6.QtNetwork import QNetworkReply, QNetworkRequest

from ritm.ui.updates import API_URL, MAX_RESPONSE, UpdateController, newer_release


class Reply(QObject):
    readyRead = Signal()
    finished = Signal()

    def __init__(self, body, status=200, error=QNetworkReply.NetworkError.NoError):
        super().__init__()
        self.body, self.status, self.failure = body, status, error
        self.aborted = False

    def read(self, count):
        data, self.body = self.body[:count], self.body[count:]
        return data

    def setReadBufferSize(self, size):
        self.buffer_size = size

    def error(self):
        return self.failure

    def attribute(self, _):
        return self.status

    def abort(self):
        self.aborted = True
        self.failure = QNetworkReply.NetworkError.OperationCanceledError
        self.finished.emit()


class Network:
    def __init__(self, reply):
        self.reply, self.requests = reply, []

    def get(self, request):
        self.requests.append(request)
        return self.reply


@pytest.fixture(scope="module", autouse=True)
def qt():
    app = QCoreApplication.instance() or QCoreApplication([])
    yield app


def release(tag="v0.2.0", **extra):
    return dict(tag_name=tag, draft=False, prerelease=False, **extra)


@pytest.mark.parametrize(
    "tag", ["v0.0.9", "v0.1.0", "v0.2.0-beta", "../attack", "v01.2.0", "", None]
)
def test_invalid_or_older_version_never_prompts(tag):
    assert newer_release(release(tag)) is None


def test_numeric_versions_and_untrusted_urls():
    data = release("v0.10.0", html_url="https://evil.example/payload")
    assert (
        newer_release(data, "0.9.0")["url"]
        == "https://github.com/Slava-silang/Ritm-Decktop/releases/tag/v0.10.0"
    )
    data["prerelease"] = True
    assert newer_release(data) is None


def test_one_check_per_start_decline_and_persisted_skip(tmp_path):
    reply = Reply(json.dumps(release()).encode())
    network = Network(reply)
    opened, offers = [], []
    controller = UpdateController(
        tmp_path, manager=network, opener=lambda url: opened.append(url.toString()) or True
    )
    controller.offered.connect(lambda: offers.append(controller.version))
    controller.start()
    controller.start()
    request = network.requests[0]
    assert len(network.requests) == 1 and request.url().toString() == API_URL
    assert not request.hasRawHeader("Authorization")
    assert (
        request.attribute(QNetworkRequest.Attribute.RedirectPolicyAttribute)
        == QNetworkRequest.RedirectPolicy.ManualRedirectPolicy
    )
    reply.finished.emit()
    assert offers == ["0.2.0"] and not opened
    assert controller.openRelease() and len(opened) == 1
    controller.skipVersion()
    controller.close()
    for tag, expected in [("v0.2.0", []), ("v0.3.0", ["0.3.0"])]:
        second_reply = Reply(json.dumps(release(tag)).encode())
        second = UpdateController(tmp_path, manager=Network(second_reply))
        actual = []
        second.offered.connect(lambda actual=actual, second=second: actual.append(second.version))
        second.start()
        second_reply.finished.emit()
        assert actual == expected
        second.close()


@pytest.mark.parametrize(
    "body,status,error",
    [
        (b"{}", 404, QNetworkReply.NetworkError.ContentNotFoundError),
        (b"{}", 403, QNetworkReply.NetworkError.ContentAccessDenied),
        (b"{}", 302, QNetworkReply.NetworkError.NoError),
        (b"broken", 200, QNetworkReply.NetworkError.NoError),
        (b"x" * (MAX_RESPONSE + 1), 200, QNetworkReply.NetworkError.NoError),
        (b"{}", 200, QNetworkReply.NetworkError.SslHandshakeFailedError),
    ],
)
def test_network_failures_are_quiet_and_bounded(tmp_path, body, status, error):
    reply = Reply(body, status, error)
    controller = UpdateController(tmp_path, manager=Network(reply))
    offers = []
    controller.offered.connect(lambda: offers.append(True))
    controller.start()
    reply.finished.emit()
    assert not offers and controller.version == ""
    controller.close()


def test_shutdown_cancels_request_without_late_offer(tmp_path):
    reply = Reply(json.dumps(release()).encode())
    controller = UpdateController(tmp_path, manager=Network(reply))
    offers = []
    controller.offered.connect(lambda: offers.append(True))
    controller.start()
    controller.close()
    assert reply.aborted and not offers
    controller.start()
    assert controller._reply is None


def test_update_dialog_gui_with_decline_and_open(tmp_path):
    import os
    import subprocess
    import sys
    from pathlib import Path

    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("ui_updates_scenario.py")), str(tmp_path)],
        env={
            **os.environ,
            "QT_QPA_PLATFORM": "offscreen",
            "QT_QUICK_BACKEND": "software",
            **{f"XDG_{key}_HOME": str(tmp_path / key) for key in ("DATA", "CONFIG", "CACHE")},
        },
        capture_output=True,
        text=True,
        timeout=45,
    )
    assert result.returncode == 0, result.stdout + result.stderr
