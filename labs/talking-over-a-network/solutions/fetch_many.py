"""Fetches five slow pages, one after another and then several at once."""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

sys.path.append(str(Path(__file__).resolve().parent.parent))

from town_server import running  # noqa: E402

TOWNS = ["Oslo", "Kochi", "Lagos", "Bremen", "São Paulo"]


def degrees(address, name):
    query = urlencode({"town": name})
    with urlopen(f"{address}/slow?{query}", timeout=5) as reply:
        return json.load(reply)["degrees"]


with running() as town:
    one_by_one = [degrees(town.address, name) for name in TOWNS]
    print("at once, with a loop:", town.most_at_work)

    with ThreadPoolExecutor(max_workers=3) as pool:
        waiting = [pool.submit(degrees, town.address, name) for name in TOWNS]
        together = [task.result() for task in waiting]
    print("at once, with a pool, more than 1:", town.most_at_work > 1)
    print("at once, with a pool, more than 3:", town.most_at_work > 3)

print("the same answers in the same order:", together == one_by_one)
for name, found in zip(TOWNS, together):
    print(f"{name}: {found}")
