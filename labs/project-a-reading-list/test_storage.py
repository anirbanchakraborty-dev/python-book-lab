"""Checks the database."""

from datetime import date

import pytest
from errors import AlreadyThere, NotThere
from models import Book, NewBook
from storage import ReadingList

HARBOR = NewBook("The Harbor", "Mei Lin")


def test_book_is_there_when_the_file_is_opened_again(tmp_path):
    ReadingList(tmp_path / "books.db").add(HARBOR)
    again = ReadingList(tmp_path / "books.db")
    assert again.books() == [Book(1, "The Harbor", "Mei Lin")]


def test_same_book_is_refused(tmp_path):
    books = ReadingList(tmp_path / "books.db")
    books.add(HARBOR)
    with pytest.raises(AlreadyThere, match="THE HARBOR"):
        books.add(NewBook("THE HARBOR", "mei lin"))
    assert len(books.books()) == 1


def test_read_book_has_a_day(tmp_path):
    books = ReadingList(tmp_path / "books.db")
    books.add(HARBOR)
    books.mark_read(1, date(2027, 3, 9))
    assert books.books()[0].read_on == date(2027, 3, 9)


def test_unknown_number(tmp_path):
    with pytest.raises(NotThere, match="no book 4"):
        ReadingList(tmp_path / "books.db").mark_read(4, date(2027, 3, 9))


def test_quotes_stay_text(tmp_path):
    books = ReadingList(tmp_path / "books.db")
    title = "x'); DROP TABLE books; --"
    books.add(NewBook(title, "O'Brien"))
    assert [book.title for book in books.books()] == [title]


def test_file_can_be_deleted_afterwards(tmp_path):
    path = tmp_path / "books.db"
    ReadingList(path).add(HARBOR)
    path.unlink()  # Windows refuses this while a connection is open
    assert not path.exists()
