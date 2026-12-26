"""Puts what somebody typed into the page without any change."""

from urllib.parse import parse_qs, urlsplit

from answering import Answering
from serving import serve


class Hello(Answering):
    """Greets the name in the address."""

    def do_GET(self):
        values = parse_qs(urlsplit(self.path).query)
        name = values.get("name", ["you"])[0]
        self.send_text(200, f'<p title="{name}">Hello, {name}!</p>\n')


if __name__ == "__main__":
    serve(Hello)
