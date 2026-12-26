"""Counts votes in a file, so that they outlast the server."""

import json
import sys
from pathlib import Path
from threading import Lock

sys.path.append(str(Path(__file__).resolve().parent.parent))

from answering import Answering  # noqa: E402
from serving import serve  # noqa: E402

FILE = Path("votes.json")
CHOICES = ["rye", "wheat"]
lock = Lock()  # two requests may arrive at once


def load():
    if not FILE.exists():
        return dict.fromkeys(CHOICES, 0)
    return json.loads(FILE.read_text(encoding="utf-8"))


def add(choice):
    """Add one vote. Only one request at a time may read and write the file."""
    with lock:
        votes = load()
        votes[choice] += 1
        FILE.write_text(json.dumps(votes), encoding="utf-8")


class Votes(Answering):
    """Shows the votes and takes new ones."""

    def do_GET(self):
        with lock:
            votes = load()
        lines = [f"<p>{kind}: {count}</p>\n" for kind, count in votes.items()]
        for kind in CHOICES:
            lines.append(f'<button name="bread" value="{kind}">{kind}</button>\n')
        self.send_text(200, f'<form method="post">\n{"".join(lines)}</form>\n')

    def do_POST(self):
        try:
            choice = self.read_form().get("bread")
        except ValueError as error:
            self.send_text(400, f"<p>Refused: {error}.</p>\n")
            return
        if choice not in CHOICES:
            self.send_text(400, "<p>Choose rye or wheat.</p>\n")
            return
        add(choice)
        self.send_to("/")


if __name__ == "__main__":
    serve(Votes)
