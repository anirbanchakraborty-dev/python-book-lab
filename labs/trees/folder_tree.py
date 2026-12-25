"""Prints a folder and everything inside it as an indented tree."""

from pathlib import Path


def show(path, depth=0):
    """Print one name, then the names below it, two spaces further in."""
    print("  " * depth + path.name)
    if path.is_dir():
        for child in sorted(path.iterdir()):
            show(child, depth + 1)


show(Path("home"))
