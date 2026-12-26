"""Asks a server that never answers, and sets no time limit."""

from contextlib import suppress
from threading import Thread
from urllib.request import urlopen

from town_server import running


def ask(address):
    with suppress(OSError):  # the server ends the wait when it stops
        urlopen(f"{address}/silent")


with running() as town:
    asking = Thread(target=ask, args=(town.address,), daemon=True)
    asking.start()
    asking.join(timeout=2)  # so that this program itself can end
    print("still waiting after 2 seconds:", asking.is_alive())
    print("without the thread the program would wait until the server gives up")
