"""Saves a library to a JSON file and reads it back."""

import json
from datetime import date
from pathlib import Path

from errors import CatalogDamaged, LibraryError
from library import Library
from models import Book, Loan, Member, Status


def save(library: Library, path: Path) -> None:
    """Write the whole library to a file."""
    data = {
        "members": [
            {"code": member.code, "name": member.name}
            for member in library.members.values()
        ],
        "books": [
            {
                "code": book.code,
                "title": book.title,
                "author": book.author,
                "status": book.status.value,
                "loan": loan_to_data(book.loan),
            }
            for book in library.books.values()
        ],
    }
    text = json.dumps(data, indent=2, ensure_ascii=False)
    path.write_text(text + "\n", encoding="utf-8")


def loan_to_data(loan: Loan | None) -> dict[str, str] | None:
    """Return a loan as JSON can hold it, with the member's code only."""
    if loan is None:
        return None
    return {"member": loan.member.code, "due": loan.due.isoformat()}


def load(path: Path) -> Library:
    """Read a library from a file, or start an empty one if there is no file."""
    library = Library()
    if not path.exists():
        return library
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data["members"]:
            library.add_member(Member(item["code"], item["name"]))
        for item in data["books"]:
            loan = None
            if item["loan"]:
                member = library.find_member(item["loan"]["member"])
                loan = Loan(member, date.fromisoformat(item["loan"]["due"]))
            status = Status(item["status"])
            book = Book(item["code"], item["title"], item["author"], status, loan)
            library.add_book(book)
    except (LibraryError, ValueError, KeyError, TypeError) as error:
        raise CatalogDamaged(f"{path} cannot be read") from error
    return library
