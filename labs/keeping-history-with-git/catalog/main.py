"""Keeps the catalog of a small library from the command line."""

import csv
import sys
from datetime import date
from pathlib import Path

from errors import LibraryError
from library import Library
from models import Book, Member
from storage import load, save

CATALOG = Path("catalog.json")
USAGE = """Usage: python3 main.py DATE COMMAND
  import FILE.csv
  book CODE TITLE AUTHOR
  member CODE NAME
  lend BOOK MEMBER
  return BOOK
  lost BOOK
  list
  overdue"""


def import_books(library: Library, name: str) -> int:
    """Add every book of a CSV file and return how many there are."""
    with open(name, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for column in ["code", "title", "author"]:
            if column not in (reader.fieldnames or []):
                raise LibraryError(f"{name} has no column called {column}")
        books = []
        for row in reader:
            if not all(row.values()):
                raise LibraryError(f"line {reader.line_num} of {name} lacks a value")
            books.append(Book(row["code"], row["title"], row["author"]))
    for book in books:
        library.add_book(book)
    return len(books)


def list_books(library: Library) -> list[str]:
    """Return one line for each book."""
    lines = []
    for book in library.books.values():
        line = f"{book.code:<4}{book.title:<14}{book.author:<12}{book.status.value}"
        if book.loan:
            line += f", {book.loan.member.name}, due {book.loan.due}"
        lines.append(line)
    return lines or ["There are no books yet."]


def list_overdue(library: Library, today: date) -> list[str]:
    """Return one line for each late book."""
    lines = []
    for book, loan in library.overdue(today):
        days = (today - loan.due).days
        late = "1 day" if days == 1 else f"{days} days"
        lines.append(f"{book.title}: {loan.member.name}, {late} late")
    return lines or [f"Nothing is late on {today}."]


def carry_out(library: Library, words: list[str], today: date) -> list[str] | None:
    """Do what a command asks and return its lines, or None if it is unknown."""
    match words:
        case ["import", name]:
            return [f"Books added: {import_books(library, name)}"]
        case ["book", code, title, author]:
            library.add_book(Book(code, title, author))
            return [f"Book added: {title}"]
        case ["member", code, name]:
            library.add_member(Member(code, name))
            return [f"Member added: {name}"]
        case ["lend", book_code, member_code]:
            loan = library.lend(book_code, member_code, today)
            return [f"Lent to {loan.member.name} until {loan.due}"]
        case ["return", code]:
            return [f"Returned: {library.take_back(code).title}"]
        case ["lost", code]:
            return [f"Lost: {library.mark_lost(code).title}"]
        case ["list"]:
            return list_books(library)
        case ["overdue"]:
            return list_overdue(library, today)
        case _:
            return None


def main(arguments: list[str]) -> int:
    """Carry out one command and return the exit code."""
    if len(arguments) < 2:
        print(USAGE, file=sys.stderr)
        return 1
    try:
        today = date.fromisoformat(arguments[0])
    except ValueError:
        print(f"{arguments[0]} is not a date", file=sys.stderr)
        return 1
    try:
        library = load(CATALOG)
        lines = carry_out(library, arguments[1:], today)
    except LibraryError as error:
        print("Refused:", error, file=sys.stderr)
        return 1
    except FileNotFoundError as error:
        print(f"There is no file called {error.filename}.", file=sys.stderr)
        return 1
    if lines is None:
        print(USAGE, file=sys.stderr)
        return 1
    save(library, CATALOG)
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
