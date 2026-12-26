"""Keeps the reading list in a database."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import date
from pathlib import Path

from errors import AlreadyThere, NotThere
from models import Book, NewBook

TABLE = """CREATE TABLE IF NOT EXISTS books (
    number INTEGER PRIMARY KEY,
    title TEXT NOT NULL COLLATE NOCASE,
    author TEXT NOT NULL COLLATE NOCASE,
    read_on TEXT,
    UNIQUE (title, author))"""

COLUMNS = "number, title, author, read_on"


class ReadingList:
    """The books in one database file.

    Every method opens the file and closes it again, because the web server
    answers each request in a thread of its own, and a connection belongs to
    the thread that made it.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        with self.database() as db:
            db.execute(TABLE)

    @contextmanager
    def database(self) -> Iterator[sqlite3.Connection]:
        """Lend a connection. Keep the changes, or none if something fails."""
        db = sqlite3.connect(self.path)
        try:
            with db:
                yield db
        finally:
            db.close()

    def add(self, book: NewBook) -> Book:
        """Write a new book down and return it with its number."""
        try:
            with self.database() as db:
                done = db.execute(
                    "INSERT INTO books (title, author) VALUES (?, ?)",
                    (book.title, book.author),
                )
        except sqlite3.IntegrityError:
            raise AlreadyThere(f"{book.title} is already in the list") from None
        assert done.lastrowid is not None  # an INSERT always sets it
        return Book(done.lastrowid, book.title, book.author)

    def books(self) -> list[Book]:
        """Return every book, in the order in which they were added."""
        with self.database() as db:
            rows = db.execute(f"SELECT {COLUMNS} FROM books ORDER BY number")
            return [book_from(row) for row in rows]

    def mark_read(self, number: int, day: date) -> Book:
        """Write down the day on which a book was read and return the book."""
        with self.database() as db:
            db.execute(
                "UPDATE books SET read_on = ? WHERE number = ?",
                (day.isoformat(), number),
            )
            row = db.execute(
                f"SELECT {COLUMNS} FROM books WHERE number = ?", (number,)
            ).fetchone()
        if row is None:
            raise NotThere(f"there is no book {number}")
        return book_from(row)


def book_from(row: tuple[int, str, str, str | None]) -> Book:
    """Turn a row of the table into a book."""
    number, title, author, read_on = row
    return Book(number, title, author, date.fromisoformat(read_on) if read_on else None)
