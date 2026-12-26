"""Checks the kind of a reply before reading it as JSON."""

import json
from urllib.request import urlopen

from town_server import running


def get_json(address):
    """Return the data at an address, or raise ValueError if it is not JSON."""
    with urlopen(address, timeout=5) as reply:
        kind = reply.headers.get_content_type()
        if kind != "application/json":
            raise ValueError(f"expected JSON and got {kind}")
        return json.load(reply)


with running() as town:
    for path in ["/weather?town=Oslo", "/"]:
        try:
            print(path, get_json(town.address + path))
        except ValueError as error:
            print(path, "refused:", error)
