"""Offers the same prices as a page for people and as JSON for programs."""

import json

from answering import Answering
from serving import serve

PRICES = {"rye": 420, "wheat": 380}


class Prices(Answering):
    """Answers two addresses."""

    def do_GET(self):
        if self.path == "/prices":
            rows = "".join(
                f"<tr><td>{kind}</td><td>{cents / 100:.2f}</td></tr>\n"
                for kind, cents in PRICES.items()
            )
            self.send_text(200, f"<table>\n{rows}</table>\n")
        elif self.path == "/prices.json":
            self.send_text(200, json.dumps(PRICES), "application/json")
        else:
            self.send_text(404, "<p>No such page.</p>\n")


if __name__ == "__main__":
    serve(Prices)
