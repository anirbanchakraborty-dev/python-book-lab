"""A web server that answers one address with a greeting."""

from http.server import BaseHTTPRequestHandler

from serving import serve


class Greeting(BaseHTTPRequestHandler):
    """Answers one request."""

    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        body = "Good morning, and welcome!\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    serve(Greeting)
