"""Makes the HTML pages. Every value from outside passes through escape()."""

from html import escape

from models import Book

FORM = """<form method="post" action="/books">
<label>Title <input name="title"></label>
<label>Author <input name="author"></label>
<button>Add</button>
</form>"""


def whole_page(title: str, body: str) -> str:
    """Return a complete page around a body that is HTML already."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>{escape(title)}</title></head>
<body>
<h1>{escape(title)}</h1>
{body}
</body>
</html>
"""


def list_page(books: list[Book]) -> str:
    """Return the page with every book and the form for a new one."""
    items = "\n".join(book_item(book) for book in books)
    return whole_page("Books to read", f"<ul>\n{items}\n</ul>\n{FORM}")


def book_item(book: Book) -> str:
    """Return one line of the list, with a button while the book is unread."""
    text = f"{escape(book.title)}, {escape(book.author)}"
    if book.read_on:
        return f"<li>{text}, read on {book.read_on}</li>"
    button = f'<form method="post" action="/books/{book.number}/read">'
    return f"<li>{text} {button}<button>Read</button></form></li>"


def problem_page(title: str, text: str) -> str:
    """Return a page that says what went wrong and leads back to the list."""
    body = f'<p>{escape(text)}</p>\n<p><a href="/">Back to the list</a></p>'
    return whole_page(title, body)
