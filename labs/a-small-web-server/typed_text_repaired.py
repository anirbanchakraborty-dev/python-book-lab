"""Escapes what somebody typed, so that it stays text in the page."""

from html import escape
from urllib.parse import parse_qs, urlsplit

from answering import Answering
from serving import serve


class SafeHello(Answering):
    """Greets the name in the address."""

    def do_GET(self):
        values = parse_qs(urlsplit(self.path).query)
        name = escape(values.get("name", ["you"])[0])
        self.send_text(200, f'<p title="{name}">Hello, {name}!</p>\n')


if __name__ == "__main__":
    serve(SafeHello)
