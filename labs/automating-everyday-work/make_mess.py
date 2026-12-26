"""Makes a folder of mixed files to practice on. The photographs are only text."""

import os
import sys
from datetime import datetime
from pathlib import Path

FOLDER = Path("downloads")
FILES = [
    ("beach.jpg", "a picture of the beach", datetime(2027, 2, 14, 12)),
    ("beach copy.jpg", "a picture of the beach", datetime(2027, 3, 21, 12)),
    ("cake.jpg", "a picture of the table", datetime(2027, 3, 21, 12)),
    ("notes.txt", "call the bakery", datetime(2027, 3, 9, 12)),
    ("receipt.pdf", "bicycle, 180", datetime(2027, 3, 3, 12)),
    ("song.mp3", "la la la", datetime(2027, 2, 27, 12)),
    ("2027-03/notes.txt", "buy paint", datetime(2027, 3, 2, 12)),
    ("old/letter.txt", "Dear Mei", datetime(2026, 12, 30, 12)),
]


def main():
    """Make the folder, unless there is one already."""
    if FOLDER.exists():
        print(f"There is already a folder called {FOLDER}.", file=sys.stderr)
        return 1
    for name, text, changed in FILES:
        path = FOLDER / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        seconds = changed.timestamp()
        os.utime(path, (seconds, seconds))
    print("Files made:", len(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
