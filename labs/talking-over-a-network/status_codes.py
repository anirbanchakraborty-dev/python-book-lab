"""Asks for six addresses and prints the status code of each reply."""

from urllib.error import HTTPError
from urllib.request import urlopen

from town_server import running

PATHS = [
    "/weather?town=Oslo",
    "/old-weather?town=Oslo",
    "/weather",
    "/weather?town=Atlantis",
    "/broken",
    "/busy",
]

with running() as town:
    for path in PATHS:
        try:
            with urlopen(town.address + path, timeout=5) as reply:
                arrived = reply.url.removeprefix(town.address)
                print(path, reply.status, reply.reason, "from", arrived)
        except HTTPError as error:
            with error:
                print(path, error.code, error.reason, error.read())
    print("requests the server saw:", len(town.seen))
