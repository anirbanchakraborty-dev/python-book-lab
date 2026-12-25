"""Counts the files in every folder, the inner folders before the outer ones."""

from pathlib import Path


def count_files(path):
    """Return how many files lie below a path, and print each folder."""
    if not path.is_dir():
        return 1
    total = 0
    for child in sorted(path.iterdir()):
        total = total + count_files(child)
    print(f"{path.as_posix():20} {total}")
    return total


count_files(Path("home"))
