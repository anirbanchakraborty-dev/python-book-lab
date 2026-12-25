"""Waits for five simulated downloads, first in turn and then together."""

import time
from concurrent.futures import ThreadPoolExecutor

SECONDS = {"news": 0.6, "weather": 0.2, "map": 0.8, "photo": 0.4, "song": 1.0}


def download(name):
    """Wait as long as a real download would, and return a text."""
    time.sleep(SECONDS[name])
    return f"the {name}"


start = time.perf_counter()
in_turn = [download(name) for name in SECONDS]
print(f"in turn:  {time.perf_counter() - start:.1f} seconds")

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as pool:
    together = list(pool.map(download, SECONDS))
print(f"together: {time.perf_counter() - start:.1f} seconds")

print(together)
print("the same results, in the same order:", in_turn == together)
