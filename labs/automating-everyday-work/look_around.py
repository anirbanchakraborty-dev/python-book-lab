"""Lists every file under a folder, with its size and the day it was changed."""

from datetime import datetime
from pathlib import Path

FOLDER = Path("downloads")

for path in sorted(FOLDER.rglob("*")):
    if path.is_file():
        facts = path.stat()
        changed = datetime.fromtimestamp(facts.st_mtime)
        name = path.relative_to(FOLDER).as_posix()
        print(f"{name:<24}{facts.st_size:>3} bytes  {changed:%Y-%m-%d}")
