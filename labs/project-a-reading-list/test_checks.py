"""Checks the checks."""

import pytest
from checks import LONGEST, check_book, check_number, read_form, read_json
from errors import BadInput
from models import NewBook


def test_good_book_is_tidied():
    fields = {"title": "  The \n Harbor ", "author": "Mei Lin"}
    assert check_book(fields) == NewBook("The Harbor", "Mei Lin")


@pytest.mark.parametrize(
    "fields, words",
    [
        ({"title": "The Harbor"}, "needs a title and an author"),
        ({"title": "A", "author": "B", "price": 1}, "nothing else"),
        ({"title": " ", "author": "B"}, "title is empty"),
        ({"title": "A", "author": 7}, "author must be text"),
        ({"title": "A" * (LONGEST + 1), "author": "B"}, "longer than 200"),
        ({"title": "A\x00", "author": "B"}, "cannot be printed"),
    ],
)
def test_bad_book_is_refused(fields, words):
    with pytest.raises(BadInput, match=words):
        check_book(fields)


def test_longest_title_is_allowed():
    assert check_book({"title": "A" * LONGEST, "author": "B"}).title == "A" * LONGEST


@pytest.mark.parametrize("body", [b"", b"{", b"\xff", b"[]", b'"A"', b"[" * 100_000])
def test_bad_json_is_refused(body):
    with pytest.raises(BadInput, match="JSON"):
        read_json(body)


def test_form():
    book = read_form(b"title=Bread+%26+Salt&author=S%C3%A3o+Marsh")
    assert book == NewBook("Bread & Salt", "São Marsh")


@pytest.mark.parametrize(
    "body", [b"", b"\xff", b"title=%FF&author=B", b"title=A&title=C&author=B"]
)
def test_bad_form_is_refused(body):
    with pytest.raises(BadInput):
        read_form(body)


@pytest.mark.parametrize("text", ["", "-1", "1.5", "one", "²", "9" * 10])
def test_bad_number_is_refused(text):
    with pytest.raises(BadInput):
        check_number(text)
