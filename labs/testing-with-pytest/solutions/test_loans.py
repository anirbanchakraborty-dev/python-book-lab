from datetime import date

import pytest

from errors import NotAvailable, NotFound, NotLent
from library import Library
from models import Book, Member, Status

LENT_ON = date(2027, 3, 1)
DUE = date(2027, 3, 22)


def small_library() -> Library:
    """Return a new library with two books and two members."""
    library = Library()
    library.add_book(Book("B1", "The Harbor", "Mei Lin"))
    library.add_book(Book("B2", "Winter Bread", "Leo Costa"))
    library.add_member(Member("M1", "Anna Berg"))
    library.add_member(Member("M2", "Omar Haddad"))
    return library


def test_loan_names_the_member_and_the_last_day():
    library = small_library()
    loan = library.lend("B1", "M1", LENT_ON)
    assert loan.member.name == "Anna Berg"
    assert loan.due == DUE
    assert library.find_book("B1").status is Status.LENT


def test_book_is_lent_once_only():
    library = small_library()
    library.lend("B1", "M1", LENT_ON)
    with pytest.raises(NotAvailable, match="The Harbor is lent"):
        library.lend("B1", "M2", LENT_ON)
    assert library.find_book("B1").loan.member.name == "Anna Berg"


def test_lost_book_is_not_lent():
    library = small_library()
    library.mark_lost("B1")
    with pytest.raises(NotAvailable, match="The Harbor is lost"):
        library.lend("B1", "M1", LENT_ON)


def test_returned_book_can_be_lent_again():
    library = small_library()
    library.lend("B1", "M1", LENT_ON)
    library.take_back("B1")
    assert library.lend("B1", "M2", LENT_ON).member.name == "Omar Haddad"


def test_book_that_was_not_lent_cannot_come_back():
    with pytest.raises(NotLent):
        small_library().take_back("B1")


@pytest.mark.parametrize("book, member", [("B9", "M1"), ("B1", "M9")])
def test_unknown_code_is_refused(book, member):
    with pytest.raises(NotFound):
        small_library().lend(book, member, LENT_ON)


@pytest.mark.parametrize(
    "today, titles",
    [
        (date(2027, 3, 21), []),
        (date(2027, 3, 22), []),
        (date(2027, 3, 23), ["The Harbor"]),
    ],
)
def test_book_is_overdue_only_after_its_last_day(today, titles):
    library = small_library()
    library.lend("B1", "M1", LENT_ON)
    assert [book.title for book, _ in library.overdue(today)] == titles


def test_book_kept_longest_comes_first():
    library = small_library()
    library.lend("B2", "M1", date(2027, 3, 5))
    library.lend("B1", "M2", LENT_ON)
    late = library.overdue(date(2027, 4, 30))
    assert [book.code for book, _ in late] == ["B1", "B2"]
