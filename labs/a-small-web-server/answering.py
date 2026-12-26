"""What the later servers of this chapter share: reading a form, sending a page."""

from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs

LONGEST = 10_000  # bytes of a form that the server is willing to read


class Answering(BaseHTTPRequestHandler):
    """A handler with a few helpers. The servers build on it."""

    def send_text(self, status, text, kind="text/html"):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_to(self, path):
        """Tell the browser to ask for another page."""
        self.send_response(303)
        self.send_header("Location", path)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def read_body(self):
        """Return the bytes of the request, or raise ValueError."""
        length = self.headers.get("Content-Length", "")
        if not (length.isascii() and length.isdigit()):
            raise ValueError("the length is missing")
        if int(length) > LONGEST:
            self.close_connection = True  # the rest is left unread
            raise ValueError("the message is too long")
        return self.rfile.read(int(length))

    def read_form(self):
        """Return the fields of a form as a dictionary of texts."""
        found = parse_qs(self.read_body().decode("utf-8"), keep_blank_values=True)
        return {name: values[0] for name, values in found.items()}
