"""Runs the server for a moment, for the stages and for the tests."""

from collections.abc import Iterator
from contextlib import contextmanager
from datetime import date
from pathlib import Path
from threading import Thread

from server import HERE, BookServer
from storage import ReadingList

DAY = date(2027, 3, 9)  # the server of a test believes that it is this day


@contextmanager
def running(path: Path) -> Iterator[str]:
    """Start a server on a free port, lend its address, and stop it."""
    server = BookServer(ReadingList(path), 0, today=lambda: DAY)
    thread = Thread(target=server.serve_forever, args=(0.05,))
    thread.start()
    try:
        yield f"http://{HERE}:{server.port}"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
