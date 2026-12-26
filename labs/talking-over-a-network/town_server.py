"""A small server for this chapter. It answers this computer alone.

The programs of the chapter start it themselves and stop it at the end. It can
also be started by hand with: python3 town_server.py
"""

import json
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Event, Lock, Thread
from urllib.parse import parse_qs, urlsplit

HERE = "127.0.0.1"
WEATHER = {
    "Bremen": {"town": "Bremen", "degrees": 11, "sky": "rain"},
    "Kochi": {"town": "Kochi", "degrees": 31, "sky": "sun"},
    "Lagos": {"town": "Lagos", "degrees": 33, "sky": "clouds"},
    "Oslo": {"town": "Oslo", "degrees": 2, "sky": "snow"},
    "São Paulo": {"town": "São Paulo", "degrees": 27, "sky": "sun"},
}
STORY = "".join(f"Line {number} of a long story.\n" for number in range(1, 2001))


class TownServer(ThreadingHTTPServer):
    """A server that remembers what it was asked."""

    def __init__(self, port=0):
        super().__init__((HERE, port), TownHandler)
        self.address = f"http://{HERE}:{self.server_address[1]}"
        self.seen = []  # every request, in the order in which it came
        self.reports = []
        self.at_work = 0  # slow requests in progress now
        self.most_at_work = 0
        self.lock = Lock()
        self.stopping = Event()


class TownHandler(BaseHTTPRequestHandler):
    """Answers one request."""

    def do_GET(self):
        parts = urlsplit(self.path)
        values = {name: found[0] for name, found in parse_qs(parts.query).items()}
        self.server.seen.append(f"GET {self.path}")
        match parts.path:
            case "/":
                self.answer(200, "Hello from the town server.\n")
            case "/weather":
                self.weather(values)
            case "/old-weather":
                self.answer(301, "Moved.\n", {"Location": f"/weather?{parts.query}"})
            case "/towns":
                self.towns(values)
            case "/busy":
                self.busy()
            case "/slow":
                self.slow(values)
            case "/drops":
                self.drops()
            case "/story":
                self.answer(200, STORY)
            case "/broken":
                self.answer(500, "The server made a mistake.\n")
            case "/silent":
                self.server.stopping.wait()  # says nothing until the server stops
            case _:
                self.answer(404, f"There is no page {parts.path} here.\n")

    def do_POST(self):
        self.server.seen.append(f"POST {self.path}")
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != "/reports":
            self.answer(404, f"There is no page {self.path} here.\n")
            return
        try:
            report = json.loads(body)
        except ValueError:
            self.answer_json(400, {"error": "the report is not JSON"})
            return
        if not isinstance(report, dict) or report.get("town") not in WEATHER:
            self.answer_json(400, {"error": "the town is not known"})
            return
        self.server.reports.append(report)
        self.answer_json(201, {"number": len(self.server.reports)})

    def weather(self, values):
        town = values.get("town")
        if town is None:
            self.answer_json(400, {"error": "the town is missing"})
        elif town not in WEATHER:
            self.answer_json(404, {"error": f"no town called {town}"})
        else:
            self.answer_json(200, WEATHER[town])

    def towns(self, values):
        """Send two names at a time and the number of the next page."""
        page = int(values.get("page", "1"))
        names = sorted(WEATHER)
        more = page * 2 < len(names)
        found = names[page * 2 - 2 : page * 2]
        self.answer_json(200, {"towns": found, "next": page + 1 if more else None})

    def busy(self):
        """Refuse twice and answer the third time."""
        if self.server.seen.count("GET /busy") < 3:
            self.answer(503, "Too busy, try again.\n", {"Retry-After": "1"})
        else:
            self.answer(200, "Now there is time for you.\n")

    def slow(self, values):
        """Take a fifth of a second, and count the requests in progress."""
        with self.server.lock:
            self.server.at_work += 1
            self.server.most_at_work = max(
                self.server.most_at_work, self.server.at_work
            )
        time.sleep(0.2)
        with self.server.lock:
            self.server.at_work -= 1
        self.answer_json(200, WEATHER[values["town"]])

    def drops(self):
        """Send six drops, a quarter of a second apart."""
        self.send_response(200)
        self.end_headers()
        for _ in range(6):
            time.sleep(0.25)
            self.wfile.write(b"drop ")

    def answer(self, status, text, headers=None, kind="text/plain"):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def answer_json(self, status, data):
        self.answer(status, json.dumps(data), kind="application/json")

    def version_string(self):
        return "TownServer"

    def date_time_string(self, timestamp=None):
        return "Mon, 01 Mar 2027 08:00:00 GMT"  # fixed, so every run looks the same

    def log_message(self, format, *args):
        pass  # the programs print what matters themselves


@contextmanager
def running():
    """Start the server on a free port, lend it, and stop it at the end."""
    server = TownServer()
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        yield server
    finally:
        server.stopping.set()
        server.shutdown()
        thread.join()
        server.server_close()


if __name__ == "__main__":
    with TownServer(8000) as town:
        print(f"The town server is at {town.address} and stops with Ctrl+C.")
        try:
            town.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
