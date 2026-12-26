"""Gathers all the text files in one folder, and keeps every one of them."""

import shutil
from pathlib import Path

from sort_by_date import free_name

texts = sorted(Path("downloads").rglob("*.txt"))
together = Path("all_texts")
together.mkdir()

for path in texts:
    target = free_name(together / path.name, taken=set())
    shutil.move(path, target)
    print(path.as_posix(), "->", target.as_posix())

left = sorted(together.iterdir())
print(f"{len(texts)} files before, {len(left)} after")
