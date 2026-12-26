"""Packs a folder into one archive and checks every file in it."""

import shutil
import sys
import zipfile
from pathlib import Path

NAME = "downloads-2027-03"


def main():
    """Make the archive, compare it with the folder and return the exit code."""
    if Path(NAME + ".zip").exists():
        print(f"There is already a {NAME}.zip.", file=sys.stderr)
        return 1
    made = shutil.make_archive(NAME, "zip", root_dir=".", base_dir="downloads")
    print("made", Path(made).name)

    paths = [path for path in sorted(Path("downloads").rglob("*")) if path.is_file()]
    with zipfile.ZipFile(made) as archive:
        for path in paths:
            same = archive.read(path.as_posix()) == path.read_bytes()
            print(path.as_posix(), "is safe" if same else "differs")
        names = [name for name in archive.namelist() if not name.endswith("/")]
    print(f"{len(paths)} files in the folder, {len(names)} in the archive")
    return 0


if __name__ == "__main__":
    sys.exit(main())
