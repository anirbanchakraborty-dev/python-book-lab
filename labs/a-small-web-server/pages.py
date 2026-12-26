"""Serves two HTML pages, each made by its own function."""

from http.server import BaseHTTPRequestHandler

from serving import serve

PAGES = {}


def page(path):
    """Write a function down as the maker of the page at a path."""

    def keep(function):
        PAGES[path] = function
        return function

    return keep


def whole_page(title, body):
    """Return a complete HTML page."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>{title}</title></head>
<body>
<h1>{title}</h1>
{body}
</body>
</html>
"""


@page("/")
def front():
    return whole_page("The Bakery", '<p><a href="/bread">Our bread</a></p>')


@page("/bread")
def bread():
    kinds = ["rye", "wheat", "seeds"]
    items = "\n".join(f"<li>{kind}</li>" for kind in kinds)
    return whole_page("Our bread", f"<ul>\n{items}\n</ul>")


class Bakery(BaseHTTPRequestHandler):
    """Looks a path up and sends its page."""

    def do_GET(self):
        make = PAGES.get(self.path)
        if make is None:
            self.send_page(404, whole_page("Not found", "<p>No such page.</p>"))
        else:
            self.send_page(200, make())

    def send_page(self, status, text):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    serve(Bakery)
