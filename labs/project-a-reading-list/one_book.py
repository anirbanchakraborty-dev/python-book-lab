"""The first stage: one book goes into the database and comes out again."""

from datetime import date
from pathlib import Path

from checks import check_book
from storage import ReadingList

books = ReadingList(Path("first.db"))
print(books.add(check_book({"title": "  The   Harbor ", "author": "Mei Lin"})))
print(books.mark_read(1, date(2027, 3, 9)))
print(books.books())
