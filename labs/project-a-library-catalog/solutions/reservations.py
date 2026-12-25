import sys
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from errors import LibraryError  # noqa: E402
from library import Library  # noqa: E402
from main import import_books  # noqa: E402
from models import Loan, Member  # noqa: E402


class Reserved(LibraryError):
    """Another member is first in the line for a book."""


class Desk:
    """A desk that holds a library and a line of members for each book."""

    def __init__(self, library: Library) -> None:
        self.library = library
        self._waiting: dict[str, list[Member]] = {}

    def reserve(self, book_code: str, member_code: str) -> int:
        """Put a member in the line for a book, and return the place in it."""
        self.library.find_book(book_code)
        member = self.library.find_member(member_code)
        line = self._waiting.setdefault(book_code, [])
        if member not in line:
            line.append(member)
        return line.index(member) + 1

    def lend(self, book_code: str, member_code: str, today: date) -> Loan:
        """Lend a book, unless someone else is first in its line."""
        member = self.library.find_member(member_code)
        line = self._waiting.get(book_code, [])
        if line and line[0] != member:
            raise Reserved(f"{book_code} is kept for {line[0].name}")
        loan = self.library.lend(book_code, member_code, today)
        if line:
            line.pop(0)
        return loan


library = Library()
import_books(library, "books.csv")
for code, name in [("M1", "Anna Berg"), ("M2", "Omar Haddad"), ("M3", "Sara Vik")]:
    library.add_member(Member(code, name))

desk = Desk(library)
print("Anna until", desk.lend("B1", "M1", date(2027, 3, 1)).due)
print("Omar is number", desk.reserve("B1", "M2"))
print("Sara is number", desk.reserve("B1", "M3"))

library.take_back("B1")
for code in ["M3", "M2"]:
    try:
        print(code, "until", desk.lend("B1", code, date(2027, 3, 10)).due)
    except LibraryError as error:
        print(code, "refused:", error)
