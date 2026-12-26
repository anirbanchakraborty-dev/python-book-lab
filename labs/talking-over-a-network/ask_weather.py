"""Asks a server on this computer for the weather in one town."""

import json
from urllib.request import urlopen

from town_server import running

with running() as town:
    with urlopen(f"{town.address}/weather?town=Kochi", timeout=5) as reply:
        weather = json.load(reply)

print(weather)
print(f"{weather['town']}: {weather['degrees']} degrees, {weather['sky']}")
