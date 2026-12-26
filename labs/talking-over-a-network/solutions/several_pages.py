"""Reads page after page until the server says that there is no next one."""

import json
import sys
from pathlib import Path
from urllib.request import urlopen

sys.path.append(str(Path(__file__).resolve().parent.parent))

from town_server import running  # noqa: E402

MOST_PAGES = 100  # in case the server never says that a page is the last


def all_towns(address):
    """Return the names from every page, in order."""
    names = []
    page = 1
    for _ in range(MOST_PAGES):
        with urlopen(f"{address}/towns?page={page}", timeout=5) as reply:
            data = json.load(reply)
        print(f"page {page}: {data}")
        names += data["towns"]
        if data["next"] is None:
            return names
        page = data["next"]
    raise RuntimeError(f"more than {MOST_PAGES} pages")


with running() as town:
    names = all_towns(town.address)
print(len(names), "towns:", ", ".join(names))
