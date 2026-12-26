"""Checks what comes from outside, before the rest of the program sees it."""

import json
from urllib.parse import parse_qs

from errors import BadInput
from models import NewBook

FIELDS = {"title", "author"}
LONGEST = 200  # characters in a title or a name


def read_json(body: bytes) -> NewBook:
    """Return the book in a JSON message, or raise BadInput."""
    try:
        found = json.loads(body.decode("utf-8"))
    except (ValueError, RecursionError):
        raise BadInput("the message is not JSON") from None
    if not isinstance(found, dict):
        raise BadInput("the message is not a JSON object")
    return check_book(found)


def read_form(body: bytes) -> NewBook:
    """Return the book in a form, or raise BadInput."""
    try:
        text = body.decode("ascii")
        found = parse_qs(
            text, keep_blank_values=True, errors="strict", max_num_fields=10
        )
    except ValueError:
        raise BadInput("the form cannot be read") from None
    if any(len(values) > 1 for values in found.values()):
        raise BadInput("a field was sent twice")
    return check_book({name: values[0] for name, values in found.items()})


def check_book(fields: dict[str, object]) -> NewBook:
    """Return a book made of exactly the two fields, or raise BadInput."""
    if set(fields) != FIELDS:
        raise BadInput("a book needs a title and an author, and nothing else")
    return NewBook(
        check_text("title", fields["title"]), check_text("author", fields["author"])
    )


def check_text(name: str, value: object) -> str:
    """Return a text on one line, without spaces at its ends."""
    if not isinstance(value, str):
        raise BadInput(f"the {name} must be text")
    text = " ".join(value.split())
    if not text:
        raise BadInput(f"the {name} is empty")
    if len(text) > LONGEST:
        raise BadInput(f"the {name} is longer than {LONGEST} characters")
    if not text.isprintable():
        raise BadInput(f"the {name} has a sign that cannot be printed")
    return text


def check_number(text: str) -> int:
    """Return the number of a book, or raise BadInput."""
    if not (text.isascii() and text.isdigit() and len(text) <= 9):
        raise BadInput("the number of a book is a whole number")
    return int(text)
