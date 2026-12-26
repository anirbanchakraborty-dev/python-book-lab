"""Gathers all the text files in one folder, and loses one of them."""

import shutil
from pathlib import Path

texts = sorted(Path("downloads").rglob("*.txt"))
together = Path("all_texts")
together.mkdir()

for path in texts:
    print(path.as_posix(), "says", path.read_text(encoding="utf-8"))
    shutil.move(path, together / path.name)

left = sorted(together.iterdir())
print(f"{len(texts)} files before, {len(left)} after")
for path in left:
    print(path.as_posix(), "says", path.read_text(encoding="utf-8"))
