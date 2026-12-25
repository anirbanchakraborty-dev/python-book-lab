"""The library itself: what may be done with its books and members."""

from dataclasses import dataclass, field
from datetime import date, timedelta

from errors import CodeUsed, NotAvailable, NotFound, NotLent
from models import Book, Loan, Member, Status

LOAN_DAYS = 21


@dataclass
class Library:
    """All books and members, each found by its code."""

    books: dict[str, Book] = field(default_factory=dict)
    members: dict[str, Member] = field(default_factory=dict)

    def add_book(self, book: Book) -> None:
        """Add a book whose code is new."""
        if book.code in self.books:
            raise CodeUsed(f"there is already a book {book.code}")
        self.books[book.code] = book

    def add_member(self, member: Member) -> None:
        """Add a member whose code is new."""
        if member.code in self.members:
            raise CodeUsed(f"there is already a member {member.code}")
        self.members[member.code] = member

    def find_book(self, code: str) -> Book:
        """Return the book with a code."""
        if code not in self.books:
            raise NotFound(f"there is no book {code}")
        return self.books[code]

    def find_member(self, code: str) -> Member:
        """Return the member with a code."""
        if code not in self.members:
            raise NotFound(f"there is no member {code}")
        return self.members[code]

    def lend(self, book_code: str, member_code: str, today: date) -> Loan:
        """Lend a book to a member and return the loan."""
        book = self.find_book(book_code)
        member = self.find_member(member_code)
        if book.status is not Status.AVAILABLE:
            raise NotAvailable(f"{book.title} is {book.status.value}")
        book.loan = Loan(member, today + timedelta(days=LOAN_DAYS))
        book.status = Status.LENT
        return book.loan

    def take_back(self, code: str) -> Book:
        """Take back a book that was lent or lost."""
        book = self.find_book(code)
        if book.status is Status.AVAILABLE:
            raise NotLent(f"{book.title} was not lent")
        book.loan = None
        book.status = Status.AVAILABLE
        return book

    def mark_lost(self, code: str) -> Book:
        """Write down that a book is lost. Its loan is kept."""
        book = self.find_book(code)
        book.status = Status.LOST
        return book

    def overdue(self, today: date) -> list[tuple[Book, Loan]]:
        """Return each book that is late, with its loan, the latest first."""
        late = [
            (book, book.loan)
            for book in self.books.values()
            if book.status is Status.LENT and book.loan and book.loan.due <= today
        ]
        return sorted(late, key=lambda pair: pair[1].due)
