"""Starts the server on this computer and talks to it."""

import json
import logging
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pytest
from storage import ReadingList
from trying import running

JSON = {"Content-Type": "application/json"}
HARBOR = {"title": "The Harbor", "author": "Mei Lin"}


def ask(address, data=None, headers=None, method=None):
    """Return the status, the text and the headers of a reply, good or bad."""
    request = Request(address, data=data, headers=headers or {}, method=method)
    try:
        reply = urlopen(request, timeout=5)
    except HTTPError as error:
        reply = error
    with reply:
        return reply.status, reply.read().decode("utf-8"), reply.headers


def add(address, book):
    return ask(f"{address}/books.json", json.dumps(book).encode("utf-8"), JSON)


def test_form_adds_a_book_and_leads_back(tmp_path):
    with running(tmp_path / "books.db") as address:
        form = urlencode(HARBOR).encode("ascii")
        status, page, _ = ask(f"{address}/books", form)
    assert status == 200
    assert "<li>The Harbor, Mei Lin " in page


def test_json_in_and_out(tmp_path):
    with running(tmp_path / "books.db") as address:
        status, text, _ = add(address, HARBOR)
        assert status == 201
        assert json.loads(text) == {"number": 1, "read_on": None} | HARBOR
        assert json.loads(ask(f"{address}/books.json")[1]) == [json.loads(text)]


def test_book_is_marked_as_read(tmp_path):
    with running(tmp_path / "books.db") as address:
        add(address, HARBOR)
        _, page, _ = ask(f"{address}/books/1/read", b"")
        assert "read on 2027-03-09" in page
        assert ask(f"{address}/books/2/read", b"")[0] == 404
        assert ask(f"{address}/books/two/read", b"")[0] == 400


def test_typed_html_stays_text(tmp_path):
    with running(tmp_path / "books.db") as address:
        add(address, {"title": "<script>alert(1)</script>", "author": '"A" & B'})
        page = ask(address)[1]
    assert "<script>" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;, &quot;A&quot; &amp; B" in page


def test_bad_book_is_refused_and_not_kept(tmp_path):
    with running(tmp_path / "books.db") as address:
        status, text, _ = add(address, {"title": "", "author": "Mei Lin"})
        assert (status, json.loads(text)) == (400, {"error": "the title is empty"})
        assert ask(f"{address}/books.json")[1] == "[]"


def test_same_book_twice(tmp_path):
    with running(tmp_path / "books.db") as address:
        assert [add(address, HARBOR)[0] for _ in range(2)] == [201, 409]


@pytest.mark.parametrize(
    "path, data, headers, status",
    [
        ("/nothing", None, {}, 404),
        ("/books.json", b"{}", {}, 415),
        ("/books.json", b"", JSON | {"Content-Length": "many"}, 411),
        ("/books.json", b"", JSON | {"Content-Length": "10001"}, 413),
        ("/", None, {"Host": "books.example"}, 403),
        ("/books/1/read", b"", {"Origin": "http://other.example"}, 403),
    ],
)
def test_refused_requests(tmp_path, path, data, headers, status):
    with running(tmp_path / "books.db") as address:
        assert ask(address + path, data, headers)[0] == status


def test_wrong_method_names_the_right_one(tmp_path):
    with running(tmp_path / "books.db") as address:
        status, _, headers = ask(f"{address}/books")
        assert (status, headers["Allow"]) == (405, "POST")
        status, _, headers = ask(address, b"")
        assert (status, headers["Allow"]) == (405, "GET")


def test_mistake_in_the_program_is_not_shown(tmp_path, monkeypatch, caplog):
    def broken(self):
        raise RuntimeError("a private detail")

    monkeypatch.setattr(ReadingList, "books", broken)
    with running(tmp_path / "books.db") as address:
        status, page, _ = ask(address)
    assert status == 500
    assert "private" not in page
    assert "a private detail" in caplog.text


def test_actions_are_recorded(tmp_path, caplog):
    caplog.set_level(logging.INFO, logger="reading_list")
    with running(tmp_path / "books.db") as address:
        add(address, HARBOR)
    assert caplog.messages == ["added 1 'The Harbor'", "POST '/books.json' 201"]


def test_many_at_once(tmp_path):
    with running(tmp_path / "books.db") as address:
        books = [{"title": f"Book {n}", "author": "Mei Lin"} for n in range(20)]
        with ThreadPoolExecutor(max_workers=5) as pool:
            replies = list(pool.map(lambda book: add(address, book), books))
        found = json.loads(ask(f"{address}/books.json")[1])
    assert {reply[0] for reply in replies} == {201}
    assert [book["number"] for book in found] == list(range(1, 21))
