"""Asks a server that has stopped."""

from urllib.error import URLError
from urllib.request import urlopen

from town_server import running

with running() as town:
    address = town.address

try:
    urlopen(address, timeout=5)
except URLError as error:
    print("no reply at all:", type(error.reason).__name__)
