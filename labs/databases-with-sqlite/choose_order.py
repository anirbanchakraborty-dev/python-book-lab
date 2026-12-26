"""Lets a user choose the order. A column's name cannot be a placeholder."""

from contextlib import closing

from move_catalog import fresh_library

COLUMNS = {"title": "title", "writer": "author"}


def titles(db, order):
    """Return the titles in an order from the list, or raise ValueError."""
    if order not in COLUMNS:
        raise ValueError(f"cannot order by {order!r}")
    query = f"SELECT title FROM books ORDER BY {COLUMNS[order]}, title"
    return [title for (title,) in db.execute(query)]


with closing(fresh_library()) as db:
    print(db.execute("SELECT title FROM books ORDER BY ?", ("title",)).fetchall())
    for order in ["title", "writer", "title; DROP TABLE books"]:
        try:
            print(order, titles(db, order))
        except ValueError as error:
            print(error)
