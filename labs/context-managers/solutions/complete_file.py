"""Writes a file that appears under its name only when it is complete."""

from contextlib import contextmanager
from pathlib import Path


@contextmanager
def complete_file(path):
    """Write to a second file, and give it the right name at the end."""
    unfinished = path.with_name(path.name + ".part")
    try:
        with open(unfinished, "w", encoding="utf-8") as file:
            yield file
        unfinished.replace(path)
    finally:
        unfinished.unlink(missing_ok=True)


menu = Path("menu.txt")
with complete_file(menu) as file:
    file.write("soup\nbread\n")
    print("while writing:", sorted(p.name for p in Path().glob("menu*")))
print("afterward:", sorted(p.name for p in Path().glob("menu*")))

try:
    with complete_file(menu) as file:
        file.write("pasta\n")
        raise RuntimeError("the kitchen caught fire")
except RuntimeError as error:
    print("error:", error)
print("afterward:", sorted(p.name for p in Path().glob("menu*")))
print("the menu:", menu.read_text(encoding="utf-8").split())
