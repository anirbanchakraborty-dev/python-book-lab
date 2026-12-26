"""Shows which copy of the package Python imports in two kinds of folder."""

import shutil
import subprocess
import tempfile
from pathlib import Path

from installing import WHEEL, find_command, install

PROGRAM = "import tempcheck; print(tempcheck.__file__)"

with tempfile.TemporaryDirectory() as temporary:
    place = Path(temporary).resolve()
    install(WHEEL, place / "environment")
    python = find_command(place / "environment", "python")
    shutil.copytree("src/tempcheck", place / "flat" / "tempcheck")
    shutil.copytree("src/tempcheck", place / "with_src" / "src" / "tempcheck")

    for folder in ["flat", "with_src"]:
        done = subprocess.run(
            [python, "-c", PROGRAM],
            cwd=place / folder,
            capture_output=True,
            encoding="utf-8",
            check=True,
        )
        found = Path(done.stdout.strip()).resolve()
        in_folder = found.is_relative_to(place / folder)
        copy = "the copy in the folder" if in_folder else "the installed copy"
        print(f"{folder:<9} import tempcheck gives {copy}")
