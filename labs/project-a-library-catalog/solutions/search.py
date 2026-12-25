import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from library import Library  # noqa: E402
from main import import_books  # noqa: E402
from models import Book  # noqa: E402


def search(library: Library, text: str) -> list[Book]:
    """Return the books whose title or author holds a text."""
    wanted = text.lower()
    return [
        book
        for book in library.books.values()
        if wanted in book.title.lower() or wanted in book.author.lower()
    ]


library = Library()
import_books(library, "books.csv")
for text in ["mei", "BREAD", "trains"]:
    titles = [book.title for book in search(library, text)]
    print(f"{text}: {', '.join(titles) or 'nothing found'}")
