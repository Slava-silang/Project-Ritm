"""Контракты кадров и переходов трёх пользовательских наборов."""

import json

import pytest
from PySide6.QtGui import QImage

from ritm.domain.companion_animation import Animation
from ritm.storage.companion import PETS, animation_assets


@pytest.mark.parametrize("pet", PETS)
def test_pack_frames_and_timing(pet):
    root = animation_assets(pet)
    data = json.loads((root / "manifest.json").read_text())
    for clip in data["clips"].values():
        assert sum(frame["ms"] for frame in clip["frames"]) == clip["duration_ms"]
        for frame in clip["frames"]:
            image = QImage(str(root / frame["file"]))
            assert (image.width(), image.height()) == (512, 512)
            assert image.hasAlphaChannel()
            assert frame["ms"] > 0
    player = Animation(data)
    assert player.frame("working").startswith("frames/focus_start/")
    player.frame("working", elapsed=data["clips"]["focus_start"]["duration_ms"])
    assert player.clip == "focus_loop"
    assert player.frame("idle").startswith("frames/focus_end/")
    player.frame("idle", elapsed=data["clips"]["focus_end"]["duration_ms"])
    assert player.clip == "idle_1"
    player.frame("idle", elapsed=3 * data["clips"]["idle_1"]["duration_ms"])
    assert player.clip == "idle_1_to_2"
    player.frame("idle", elapsed=data["clips"]["idle_1_to_2"]["duration_ms"])
    assert player.clip == "idle_2"
    player.frame("working")
    assert player.clip == "idle_2_to_1"
    player.frame("working", elapsed=data["clips"]["idle_2_to_1"]["duration_ms"])
    assert player.clip == "focus_start"
    player.frame("happy")
    assert player.frame("happy", elapsed=8000) == data["static_frames"]["happy"]
    player.frame("working")
    assert player.clip == "focus_start"
    for mode, key in (("working", "working"), ("happy", "happy"), ("idle", "idle_1")):
        assert player.frame(mode, reduced=True, elapsed=10000) == data["static_frames"][key]
    assert player.frame("paused", elapsed=10000) == data["static_frames"]["idle_1"]


def test_grounded_frames_keep_anchor():
    from ritm.platform.companion import frame_vertical_offset

    for pet, clip, index in (
        ("dragon", "focus_loop", 30),
        ("dragon", "idle_2", 2),
        ("dog", "idle_2", 2),
    ):
        root = animation_assets(pet)
        data = json.loads((root / "manifest.json").read_text())
        first = QImage(str(root / f"frames/{clip}/001.png"))
        shifted = QImage(str(root / f"frames/{clip}/{index:03}.png"))
        anchor = data["anchor_px"][1]
        assert frame_vertical_offset(first, anchor) == 0
        assert frame_vertical_offset(shifted, anchor) == 8
