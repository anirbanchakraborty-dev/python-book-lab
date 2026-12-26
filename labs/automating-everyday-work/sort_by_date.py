"""Sorts the files of a folder into folders by month.

It prints what it would do. It moves the files only when --do is given.
"""

import shutil
import sys
from datetime import datetime
from pathlib import Path

FOLDER = Path("downloads")


def month_of(path):
    """Return the month in which a file was last changed, such as 2027-03."""
    return f"{datetime.fromtimestamp(path.stat().st_mtime):%Y-%m}"


def free_name(wanted, taken):
    """Return the wanted path, or one with a number if that is in use."""
    path, number = wanted, 1
    while path.exists() or str(path).lower() in taken:
        number += 1
        path = wanted.with_name(f"{wanted.stem}-{number}{wanted.suffix}")
    return path


def plan_moves(folder):
    """Return a pair for each loose file: where it is and where it would go."""
    moves, taken = [], set()
    for path in sorted(folder.iterdir()):
        if path.is_file() and not path.name.startswith("."):
            target = free_name(folder / month_of(path) / path.name, taken)
            taken.add(str(target).lower())
            moves.append((path, target))
    return moves


def carry_out(moves):
    """Move the files and return how many were moved."""
    moved = 0
    for path, target in moves:
        try:
            target.parent.mkdir(exist_ok=True)
            if target.exists():
                raise FileExistsError(f"there is already a {target.name}")
            shutil.move(path, target)
            moved += 1
        except OSError as error:
            print(f"{path.name} was not moved: {error}", file=sys.stderr)
    return moved


def main(arguments):
    """Print the plan, carry it out if asked, and return the exit code."""
    if not FOLDER.is_dir():
        print(f"There is no folder called {FOLDER}.", file=sys.stderr)
        return 1
    moves = plan_moves(FOLDER)
    for path, target in moves:
        print(f"{path.name} -> {target.relative_to(FOLDER).as_posix()}")
    if arguments == ["--do"]:
        moved = carry_out(moves)
        print(f"Moved: {moved} of {len(moves)}")
        return 0 if moved == len(moves) else 1
    print("Nothing was moved. Add --do to move the files.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
