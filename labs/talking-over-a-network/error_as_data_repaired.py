"""Reads the data of a good reply, and the complaint of a bad one."""

import json
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

from town_server import running


def degrees(address, name):
    """Return the degrees, or raise LookupError with the server's own words."""
    query = urlencode({"town": name})
    try:
        with urlopen(f"{address}/weather?{query}", timeout=5) as reply:
            return json.load(reply)["degrees"]
    except HTTPError as error:
        with error:
            complaint = json.load(error)["error"]
        raise LookupError(f"{error.code}: {complaint}") from error


found = []
with running() as town:
    for name in ["Oslo", "Lagos", "Olso"]:
        try:
            found.append(degrees(town.address, name))
        except LookupError as error:
            print("left out,", error)
print(found)
print("average:", round(sum(found) / len(found), 1))
