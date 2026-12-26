"""Adds a search to the front page: /?words=bread shows only some books."""

import sys
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.append(str(Path(__file__).resolve().parent.parent))

from models import Book  # noqa: E402
from pages import list_page  # noqa: E402
from server import BookHandler  # noqa: E402


def search(books: list[Book], words: str) -> list[Book]:
    """Return the books that hold every word in the title or the author."""
    wanted = words.lower().split()
    return [
        book
        for book in books
        if all(word in f"{book.title} {book.author}".lower() for word in wanted)
    ]


class SearchHandler(BookHandler):
    """The same server with a search on its front page."""

    def front_page(self) -> str:
        words = parse_qs(urlsplit(self.path).query).get("words", [""])[0]
        found = search(self.server.books.books(), words)
        box = f'<form><input name="words" value="{escape(words)}"></form>'
        return list_page(found).replace("<ul>", f"{box}\n<ul>", 1)


if __name__ == "__main__":
    books = [
        Book(1, "The Harbor", "Mei Lin"),
        Book(2, "Bread & Salt", "Leo Marsh"),
        Book(3, "Bread at Home", "Omar Haddad"),
    ]
    for words in ["bread", "BREAD leo", "lin", "boat"]:
        print(f"{words}:", [book.title for book in search(books, words)])
