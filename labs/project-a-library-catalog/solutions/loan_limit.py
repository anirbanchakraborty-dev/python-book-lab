import sys
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from errors import LibraryError  # noqa: E402
from library import Library  # noqa: E402
from main import import_books  # noqa: E402
from models import Loan, Member  # noqa: E402


class TooManyLoans(LibraryError):
    """A member already has as many books as the library allows."""


class LimitedLibrary(Library):
    """A library that lends each member two books at most."""

    limit = 2

    def lend(self, book_code: str, member_code: str, today: date) -> Loan:
        """Lend a book, unless the member has reached the limit."""
        member = self.find_member(member_code)
        loans = [
            book.loan
            for book in self.books.values()
            if book.loan and book.loan.member == member
        ]
        if len(loans) >= self.limit:
            raise TooManyLoans(f"{member.name} already has {len(loans)} books")
        return super().lend(book_code, member_code, today)


library = LimitedLibrary()
import_books(library, "books.csv")
library.add_member(Member("M1", "Anna Berg"))
today = date(2027, 3, 1)
for code in ["B1", "B2", "B3"]:
    try:
        print(code, "until", library.lend(code, "M1", today).due)
    except LibraryError as error:
        print(code, "refused:", error)

library.take_back("B1")
print("B3 until", library.lend("B3", "M1", today).due)
