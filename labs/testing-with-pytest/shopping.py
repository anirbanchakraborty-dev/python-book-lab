from pathlib import Path


def save_list(items: list[str], path: Path) -> None:
    """Write one item on each line of a file."""
    path.write_text("".join(f"{item}\n" for item in items), encoding="utf-8")


def read_list(path: Path) -> list[str]:
    """Return the items of a file, or an empty list if there is no file."""
    if not path.exists():
        return []
    return path.read_text(encoding="utf-8").splitlines()
