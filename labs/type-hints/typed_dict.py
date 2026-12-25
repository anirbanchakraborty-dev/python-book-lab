from typing import TypedDict


class Book(TypedDict):
    """What is written down about one book."""

    title: str
    pages: int


def hours(book: Book) -> float:
    """Return the time to read a book, at 40 pages an hour."""
    return book["pages"] / 40


harbor: Book = {"title": "The Harbor", "pages": 320}
winter: Book = {"title": "Winter Bread", "pages": "210"}
island: Book = {"title": "Island Maps"}
print(hours(harbor))
print(type(harbor))
print(harbor["titel"] if "titel" in harbor else "no such key")
