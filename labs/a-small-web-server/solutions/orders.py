"""Takes orders as JSON, checks them and answers in JSON."""

import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from answering import Answering  # noqa: E402
from serving import serve  # noqa: E402

MENU = ["rye", "wheat"]
ORDERS = []


def check(order):
    """Return an order that can be trusted, or raise ValueError."""
    if not isinstance(order, dict) or set(order) != {"bread", "count"}:
        raise ValueError("an order needs a bread and a count, and nothing else")
    if order["bread"] not in MENU:
        raise ValueError("the bread is not on the menu")
    if type(order["count"]) is not int or not 1 <= order["count"] <= 20:
        raise ValueError("the count must be a whole number from 1 to 20")
    return order


class Orders(Answering):
    """Offers and takes orders at one address."""

    def do_GET(self):
        self.send_json(200, ORDERS)

    def do_POST(self):
        try:
            order = check(json.loads(self.read_body()))
        except json.JSONDecodeError:
            self.send_json(400, {"error": "the message is not JSON"})
        except ValueError as error:
            self.send_json(400, {"error": str(error)})
        else:
            ORDERS.append(order)
            self.send_json(201, {"number": len(ORDERS)})

    def send_json(self, status, data):
        self.send_text(status, json.dumps(data), "application/json")


if __name__ == "__main__":
    serve(Orders)
