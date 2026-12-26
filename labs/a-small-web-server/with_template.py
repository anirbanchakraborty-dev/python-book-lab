"""Greets a name with a t-string page. Needs Python 3.14 or newer."""

from urllib.parse import parse_qs, urlsplit

from answering import Answering
from rendering import render
from serving import serve


class TemplateHello(Answering):
    """Greets every name in the address."""

    def do_GET(self):
        names = parse_qs(urlsplit(self.path).query).get("name", ["you"])
        items = [t"<li>{name}</li>" for name in names]
        self.send_text(200, render(t"<ul>{items}</ul>\n<p>Names: {len(names)}</p>\n"))


if __name__ == "__main__":
    serve(TemplateHello)
