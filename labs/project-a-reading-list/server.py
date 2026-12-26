"""Offers a reading list through a web page and as JSON, on this computer alone."""

import json
import logging
from collections.abc import Callable
from datetime import date
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from checks import check_number, read_form, read_json
from errors import AlreadyThere, BadInput, NotThere
from models import Book
from pages import list_page, problem_page
from storage import ReadingList

HERE = "127.0.0.1"
LONGEST = 10_000  # bytes in the body of a request
FORM = "application/x-www-form-urlencoded"
JSON = "application/json"

log = logging.getLogger("reading_list")


class Refused(Exception):
    """A request that gets a status code and a short explanation."""

    def __init__(self, status: HTTPStatus, text: str, allow: str = "") -> None:
        super().__init__(text)
        self.status = status
        self.allow = allow


class BookServer(ThreadingHTTPServer):
    """A server that knows its reading list and what day it is."""

    def __init__(
        self, books: ReadingList, port: int, today: Callable[[], date] = date.today
    ) -> None:
        super().__init__((HERE, port), BookHandler)
        self.books = books
        self.today = today

    @property
    def port(self) -> int:
        """The port in use, which the computer chooses if it was asked for 0."""
        return int(self.server_address[1])


class BookHandler(BaseHTTPRequestHandler):
    """Answers one request."""

    server: BookServer
    timeout = 10  # seconds without a word before the connection is closed

    def do_GET(self) -> None:
        self.answer()

    def do_POST(self) -> None:
        self.answer()

    def answer(self) -> None:
        """Carry the request out, and turn every failure into a reply."""
        path = urlsplit(self.path).path
        try:
            self.check_sender()
            self.route(path.split("/")[1:])
        except Refused as error:
            self.send_problem(error.status, str(error), error.allow)
        except BadInput as error:
            self.send_problem(HTTPStatus.BAD_REQUEST, str(error))
        except NotThere as error:
            self.send_problem(HTTPStatus.NOT_FOUND, str(error))
        except AlreadyThere as error:
            self.send_problem(HTTPStatus.CONFLICT, str(error))
        except (ConnectionError, TimeoutError):
            raise  # nobody is there to read a reply
        except Exception:
            log.exception("%s %r failed", self.command, self.path)
            self.send_problem(
                HTTPStatus.INTERNAL_SERVER_ERROR, "the program made a mistake"
            )

    def route(self, parts: list[str]) -> None:
        """Choose what to do from the method and the parts of the path."""
        match self.command, parts:
            case "GET", [""]:
                self.send_page(HTTPStatus.OK, self.front_page())
            case "GET", ["books.json"]:
                books = [as_dict(book) for book in self.server.books.books()]
                self.send_json(HTTPStatus.OK, books)
            case "POST", ["books"]:
                book = self.server.books.add(read_form(self.read_body(FORM)))
                log.info("added %d %r", book.number, book.title)
                self.send_to_front()
            case "POST", ["books.json"]:
                book = self.server.books.add(read_json(self.read_body(JSON)))
                log.info("added %d %r", book.number, book.title)
                self.send_json(HTTPStatus.CREATED, as_dict(book))
            case "POST", ["books", number, "read"]:
                today = self.server.today()
                book = self.server.books.mark_read(check_number(number), today)
                log.info("read %d %r", book.number, book.title)
                self.send_to_front()
            case _, [""]:
                raise Refused(HTTPStatus.METHOD_NOT_ALLOWED, "only GET", "GET")
            case _, ["books.json"]:
                raise Refused(
                    HTTPStatus.METHOD_NOT_ALLOWED, "only GET or POST", "GET, POST"
                )
            case _, ["books"] | ["books", _, "read"]:
                raise Refused(HTTPStatus.METHOD_NOT_ALLOWED, "only POST", "POST")
            case _:
                raise Refused(HTTPStatus.NOT_FOUND, "there is no such page")

    def front_page(self) -> str:
        """Return the page at /. An extension may replace this method."""
        return list_page(self.server.books.books())

    # What comes in

    def check_sender(self) -> None:
        """Refuse a request that a page of another website made."""
        names = [f"{HERE}:{self.server.port}", f"localhost:{self.server.port}"]
        host = self.headers.get("Host", "")
        origin = self.headers.get("Origin", f"http://{host}")
        if host not in names or origin != f"http://{host}":
            raise Refused(HTTPStatus.FORBIDDEN, "the request comes from another place")

    def read_body(self, kind: str) -> bytes:
        """Return the body of the request if it is of the right kind and size."""
        if self.headers.get_content_type() != kind:
            raise Refused(
                HTTPStatus.UNSUPPORTED_MEDIA_TYPE, f"this address takes {kind}"
            )
        length = self.headers.get("Content-Length", "")
        if not (length.isascii() and length.isdigit()):
            raise Refused(HTTPStatus.LENGTH_REQUIRED, "the length is missing")
        if len(length) > 9 or int(length) > LONGEST:
            raise Refused(
                HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "the message is too long"
            )
        body = self.rfile.read(int(length))
        if len(body) != int(length):
            raise BadInput("the message is not whole")
        return body

    # What goes out

    def send_problem(self, status: HTTPStatus, text: str, allow: str = "") -> None:
        """Say what is wrong, in JSON to a program and on a page to a person."""
        headers = {"Allow": allow} if allow else {}
        if urlsplit(self.path).path == "/books.json":
            self.send_json(status, {"error": text}, headers)
        else:
            self.send_page(status, problem_page(status.phrase, text), headers)

    def send_page(
        self, status: HTTPStatus, page: str, headers: dict[str, str] | None = None
    ) -> None:
        self.send_body(status, "text/html; charset=utf-8", page, headers or {})

    def send_json(
        self, status: HTTPStatus, data: object, headers: dict[str, str] | None = None
    ) -> None:
        self.send_body(status, JSON, json.dumps(data), headers or {})

    def send_to_front(self) -> None:
        """Send the browser back to the list, so a reload sends nothing twice."""
        self.send_body(HTTPStatus.SEE_OTHER, "text/plain", "", {"Location": "/"})

    def send_body(
        self, status: HTTPStatus, kind: str, text: str, headers: dict[str, str]
    ) -> None:
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def log_request(self, code: int | str = "-", size: int | str = "-") -> None:
        """Record every reply with logging. Python's own server prints it."""
        status = int(code) if isinstance(code, int) else code
        log.info("%s %r %s", self.command, self.path, status)

    def log_message(self, format: str, *args: object) -> None:
        log.warning("%r", format % args)


def as_dict(book: Book) -> dict[str, object]:
    """Return a book in a shape that JSON can hold."""
    return {
        "number": book.number,
        "title": book.title,
        "author": book.author,
        "read_on": book.read_on.isoformat() if book.read_on else None,
    }
