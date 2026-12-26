"""Checks the three extensions."""

from datetime import date

import pytest
import server
from chart import count_months
from errors import BadInput
from import_csv import import_books
from models import NewBook
from search import SearchHandler
from storage import ReadingList
from test_server import ask
from trying import running


def test_search_on_the_front_page(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "BookHandler", SearchHandler)
    books = ReadingList(tmp_path / "books.db")
    books.add(NewBook("The Harbor", "Mei Lin"))
    books.add(NewBook("Bread & Salt", "Leo Marsh"))
    with running(tmp_path / "books.db") as address:
        page = ask(f"{address}/?words=BREAD")[1]
        assert "Bread &amp; Salt" in page
        assert "The Harbor" not in page
        page = ask(f"{address}/?words=%22%3E%3Cb%3E")[1]
        assert "<b>" not in page


def test_import_keeps_the_good_lines(tmp_path):
    path = tmp_path / "old.csv"
    path.write_text(
        "title,author,read_on\n"
        "The Harbor,Mei Lin,2027-01-05\n"
        ",Mei Lin,\n"
        "Night Trains,Sofia Lind,soon\n"
        "Salt\n"
        "Small Rivers,Mei Lin,\n",
        encoding="utf-8",
    )
    books = ReadingList(tmp_path / "books.db")
    added, complaints = import_books(books, path)
    assert added == 2
    assert [line.split(":")[0] for line in complaints] == ["line 3", "line 4", "line 5"]
    assert [book.title for book in books.books()] == ["The Harbor", "Small Rivers"]


def test_import_refuses_other_columns(tmp_path):
    path = tmp_path / "old.csv"
    path.write_text("name\nThe Harbor\n", encoding="utf-8")
    with pytest.raises(BadInput, match="title,author,read_on"):
        import_books(ReadingList(tmp_path / "books.db"), path)


def test_empty_months_are_counted():
    days = [date(2026, 11, 3), date(2027, 2, 1), date(2027, 2, 28)]
    assert count_months(days) == {
        "2026-11": 1,
        "2026-12": 0,
        "2027-01": 0,
        "2027-02": 2,
    }


def test_no_books_read():
    assert count_months([]) == {}
