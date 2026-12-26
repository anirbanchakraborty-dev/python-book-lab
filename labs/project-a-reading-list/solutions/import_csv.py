"""Adds the books of a CSV file, and names every line that it leaves out."""

import csv
import sys
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from checks import check_book  # noqa: E402
from errors import BadInput, BookError  # noqa: E402
from storage import ReadingList  # noqa: E402

COLUMNS = ["title", "author", "read_on"]


def import_books(books: ReadingList, path: Path) -> tuple[int, list[str]]:
    """Return the number of books added and a complaint for each line left out."""
    added = 0
    complaints = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != COLUMNS:
            raise BadInput(f"the first line must be {','.join(COLUMNS)}")
        for row in reader:
            try:
                add_row(books, row)
                added += 1
            except BookError as error:
                complaints.append(f"line {reader.line_num}: {error}")
    return added, complaints


def add_row(books: ReadingList, row: dict[str, str]) -> None:
    """Check the whole row first, and only then add the book."""
    if None in row or None in row.values():
        raise BadInput("the line does not have three columns")
    try:
        day = date.fromisoformat(row["read_on"]) if row["read_on"] else None
    except ValueError:
        raise BadInput(f"{row['read_on']} is not a day") from None
    book = books.add(check_book({"title": row["title"], "author": row["author"]}))
    if day:
        books.mark_read(book.number, day)


def main(arguments: list[str]) -> int:
    """Import one file into books.db and return the exit code."""
    if len(arguments) != 1:
        print("Usage: python3 import_csv.py FILE.csv", file=sys.stderr)
        return 1
    try:
        added, complaints = import_books(
            ReadingList(Path("books.db")), Path(arguments[0])
        )
    except (BadInput, OSError) as error:
        print(f"Refused: {error}.", file=sys.stderr)
        return 1
    print("\n".join([*complaints, f"Books added: {added}"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
