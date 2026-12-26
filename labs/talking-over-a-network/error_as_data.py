"""Treats an error page as if it were the data that was asked for."""

import json
from urllib.error import HTTPError
from urllib.request import urlopen

from town_server import running


def degrees(address, name):
    try:
        reply = urlopen(f"{address}/weather?town={name}", timeout=5)
    except HTTPError as error:
        reply = error  # it can be read like any other reply
    with reply:
        return json.load(reply).get("degrees", 0)


with running() as town:
    found = [degrees(town.address, name) for name in ["Oslo", "Lagos", "Olso"]]
print(found)
print("average:", round(sum(found) / len(found), 1))
