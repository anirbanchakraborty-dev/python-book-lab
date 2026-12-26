"""Sends its own pages for errors, and tells a stranger nothing about the cause."""

import logging
import sys
from html import escape
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from answering import Answering  # noqa: E402
from serving import serve  # noqa: E402

PRICES = {"rye": 420, "wheat": None}  # somebody forgot the price of wheat


def price(kind):
    return f"<p>{kind}: {PRICES[kind] / 100:.2f}</p>\n"


class Shop(Answering):
    """Answers /rye and /wheat."""

    def do_GET(self):
        kind = self.path.removeprefix("/")
        if kind not in PRICES:
            path = escape(self.path)
            self.send_text(404, f"<h1>Not found</h1>\n<p>There is no {path}.</p>\n")
            return
        try:
            text = price(kind)
        except Exception as error:
            logging.error("%s failed: %s", self.path, error)
            self.send_text(500, "<h1>Sorry</h1>\n<p>The mistake is ours.</p>\n")
            return
        self.send_text(200, text)


if __name__ == "__main__":
    serve(Shop)
