from datetime import date

from library import Library
from models import Book, Member


def test_loan_lasts_three_weeks():
    library = Library()
    library.add_book(Book("B1", "The Harbor", "Mei Lin"))
    library.add_member(Member("M1", "Anna Berg"))
    loan = library.lend("B1", "M1", date(2027, 3, 1))
    assert loan.due == date(2027, 3, 22)
