"""Finds files with the same contents, whatever their names are."""

import hashlib
from pathlib import Path


def groups_by(paths, key):
    """Return the lists of two or more paths for which key gives the same."""
    groups = {}
    for path in paths:
        groups.setdefault(key(path), []).append(path)
    return [group for group in groups.values() if len(group) > 1]


def size(path):
    return path.stat().st_size


def fingerprint(path):
    """Return a hash of the file's contents."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


files = [path for path in sorted(Path("downloads").rglob("*")) if path.is_file()]
print("files:", len(files))
hashed = 0
for same_size in groups_by(files, size):
    hashed += len(same_size)
    names = ", ".join(path.name for path in same_size)
    print(f"{size(same_size[0])} bytes each: {names}")
    for group in groups_by(same_size, fingerprint):
        print("  the same contents:", ", ".join(path.name for path in group))
print("files that had to be read:", hashed)
