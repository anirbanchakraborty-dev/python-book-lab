"""Adds up the files and the bytes of each kind of file, largest kind first."""

from pathlib import Path

totals = {}
for folder, _, names in Path("downloads").walk():
    for name in names:
        path = folder / name
        kind = path.suffix.lower() or "no ending"
        count, size = totals.get(kind, (0, 0))
        totals[kind] = (count + 1, size + path.stat().st_size)

for kind, (count, size) in sorted(totals.items(), key=lambda item: -item[1][1]):
    print(f"{kind:<6}files: {count}  bytes: {size}")
