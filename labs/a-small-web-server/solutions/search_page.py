"""Searches a list of titles for the words in the address."""

import sys
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.append(str(Path(__file__).resolve().parent.parent))

from answering import Answering  # noqa: E402
from serving import serve  # noqa: E402

TITLES = ["The Harbor", "Bread at Home", "Small Rivers", "Bread & Salt"]


def search(words):
    """Return the titles that hold every word, in small or capital letters."""
    words = words.lower().split()
    return [title for title in TITLES if all(word in title.lower() for word in words)]


class Search(Answering):
    """Shows a form that sends its words in the address, and what was found."""

    def do_GET(self):
        parts = urlsplit(self.path)
        if parts.path != "/":
            self.send_text(404, "<p>No such page.</p>\n")
            return
        words = parse_qs(parts.query).get("words", [""])[0]
        lines = [f'<form><input name="words" value="{escape(words)}"></form>']
        if words.strip():
            found = search(words)
            lines.append(f"<p>Found for {escape(words)}: {len(found)}</p>")
            lines += [f"<p>{escape(title)}</p>" for title in found]
        self.send_text(200, "\n".join(lines) + "\n")


if __name__ == "__main__":
    serve(Search)
