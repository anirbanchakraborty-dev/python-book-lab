"""Fails when the package was edited after the wheel was built."""

import zipfile
from pathlib import Path

from installing import WHEEL

SOURCE = Path(__file__).parent.parent / "src"


def test_wheel_holds_the_files_of_the_folder():
    in_folder = {
        path.relative_to(SOURCE).as_posix(): path.read_bytes()
        for path in SOURCE.glob("tempcheck/*.py")
    }
    with zipfile.ZipFile(WHEEL) as wheel:
        in_wheel = {
            name: wheel.read(name)
            for name in wheel.namelist()
            if name.startswith("tempcheck/")
        }
    assert in_wheel == in_folder
