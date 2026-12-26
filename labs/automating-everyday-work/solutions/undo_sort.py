"""Sorts the folder and writes down each move, or undoes the moves."""

import csv
import shutil
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from sort_by_date import FOLDER, plan_moves  # noqa: E402

MOVES = Path("moves.csv")


def sort():
    """Move the files. Each move is written down before it happens."""
    with open(MOVES, "x", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        for path, target in plan_moves(FOLDER):
            writer.writerow([path.as_posix(), target.as_posix()])
            file.flush()
            target.parent.mkdir(exist_ok=True)
            shutil.move(path, target)
            print("moved", target.as_posix())


def undo():
    """Move the files back, the last one first."""
    left = 0
    with open(MOVES, encoding="utf-8", newline="") as file:
        moves = list(csv.reader(file))
    for before, after in reversed(moves):
        if Path(before).exists() or not Path(after).exists():
            print("left alone", after)
            left += 1
        else:
            shutil.move(after, before)
            print("back", before)
    if not left:
        MOVES.unlink()  # every file is back, so the record is done with


def main(arguments):
    """Sort, or undo the last sorting."""
    if arguments not in (["sort"], ["undo"]):
        print("Usage: python3 undo_sort.py sort|undo", file=sys.stderr)
        return 1
    try:
        sort() if arguments == ["sort"] else undo()
    except FileExistsError:
        print("Undo the last sorting first, or delete moves.csv.", file=sys.stderr)
        return 1
    except FileNotFoundError as error:
        print(f"There is no {error.filename}.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
