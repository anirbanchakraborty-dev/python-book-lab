"""Sets a time limit, and shows what the limit does not cover."""

import time
from urllib.request import urlopen

from town_server import running

with running() as town:
    try:
        urlopen(f"{town.address}/silent", timeout=1)
    except TimeoutError as error:
        print("the silent page:", type(error).__name__, error)

    start = time.perf_counter()
    with urlopen(f"{town.address}/drops", timeout=1) as reply:
        print("the slow page:", reply.read())
    print("it took more than 1 second:", time.perf_counter() - start > 1)
