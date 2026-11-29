"""Load prepared runtime assets with Qt and run the staged app without touching user data."""

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from release_inputs import verify

PROBE = r"""
import json, sys
from pathlib import Path
import ritm
from PySide6.QtGui import QImage
from ritm.platform.garden_assets import load_garden_assets
from ritm.storage.companion import PETS, animation_assets
from ritm.domain.companion_animation import Animation
root = Path(sys.argv[1]).resolve() / 'src'
assert Path(ritm.__file__).resolve().is_relative_to(root)
assert len(load_garden_assets()) == 98
for pet in PETS:
    folder = animation_assets(pet)
    assert folder.resolve().is_relative_to(root)
    manifest = json.loads((folder / 'manifest.json').read_text())
    animation = Animation(manifest)
    assert (folder / animation.frame('idle')).is_file()
images = list((root / 'ritm').rglob('*.png')) + list((root / 'ritm').rglob('*.jpg'))
assert images
for path in images:
    assert not QImage(str(path)).isNull(), str(path)
print(f'Qt checked {len(images)} images, garden and 3 animations from prepared input.')
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prepared", type=Path)
    args = parser.parse_args()
    prepared = args.prepared.resolve()
    verify(prepared)
    with tempfile.TemporaryDirectory(prefix="ritm-prepared-check-") as name:
        temp = Path(name)
        env = os.environ | {
            "PYTHONPATH": str(prepared / "src"),
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONNOUSERSITE": "1",
            "QT_QPA_PLATFORM": "offscreen",
            "QT_QUICK_BACKEND": "software",
            "QML_DISABLE_DISK_CACHE": "1",
            **{f"XDG_{key}_HOME": str(temp / key) for key in ("CONFIG", "DATA", "CACHE")},
        }
        subprocess.run(
            [sys.executable, "-c", PROBE, str(prepared)], cwd=temp, env=env, check=True, timeout=45
        )
        subprocess.run(
            [sys.executable, "-m", "ritm", "--smoke-test", "--profile", str(temp / "profile")],
            cwd=temp,
            env=env,
            check=True,
            timeout=45,
        )
    verify(prepared)  # Python bytecode/Qt cache must not alter the frozen inputs.
    print("Prepared app: isolated smoke passed; inputs unchanged.")


if __name__ == "__main__":
    main()
