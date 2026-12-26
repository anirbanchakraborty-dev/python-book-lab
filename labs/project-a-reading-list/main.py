"""Keeps a list of books to read, on the command line and in a browser."""

import logging
import sys
from datetime import date
from pathlib import Path

from checks import check_book, check_number
from errors import BookError
from server import HERE, BookServer
from storage import ReadingList

DATABASE = Path("books.db")
LOG = Path("reading.log")
USAGE = """Usage: python3 main.py COMMAND
  list
  add TITLE AUTHOR
  read NUMBER [DAY]     a day looks like 2027-03-09
  serve [PORT]"""


def carry_out(words: list[str]) -> list[str] | None:
    """Do what a command asks and return its lines, or None if it is unknown."""
    match words:
        case ["list"]:
            return [str(book) for book in ReadingList(DATABASE).books()] or [
                "No books."
            ]
        case ["add", title, author]:
            book = check_book({"title": title, "author": author})
            return [str(ReadingList(DATABASE).add(book))]
        case ["read", number]:
            return [str(read(number, date.today()))]
        case ["read", number, day]:
            try:
                return [str(read(number, date.fromisoformat(day)))]
            except ValueError:
                raise BookError(f"{day} is not a day") from None
        case ["serve"]:
            return serve(8000)
        case ["serve", port] if port.isdecimal():
            return serve(int(port))
    return None


def read(number: str, day: date) -> object:
    return ReadingList(DATABASE).mark_read(check_number(number), day)


def serve(port: int) -> list[str]:
    """Run the web server until Ctrl+C."""
    logging.basicConfig(
        filename=LOG,
        encoding="utf-8",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    try:
        server = BookServer(ReadingList(DATABASE), port)
    except (OSError, OverflowError):
        raise BookError(f"port {port} cannot be used") from None
    with server:
        print(f"Open http://{HERE}:{server.port}/ in a browser.")
        print(f"Press Ctrl+C to stop. The log is in {LOG}.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return ["Stopped."]


def main(arguments: list[str]) -> int:
    """Run one command and return the exit code."""
    try:
        lines = carry_out(arguments)
    except BookError as error:
        print(f"Refused: {error}.", file=sys.stderr)
        return 1
    if lines is None:
        print(USAGE, file=sys.stderr)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
