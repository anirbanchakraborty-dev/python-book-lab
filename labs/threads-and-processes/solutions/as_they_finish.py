"""Shows each download as soon as it is finished."""

import time
from concurrent.futures import ThreadPoolExecutor, as_completed

SECONDS = {"news": 0.6, "weather": 0.2, "map": 0.8, "photo": 0.4, "song": 1.0}


def download(name):
    time.sleep(SECONDS[name])
    return f"the {name}"


with ThreadPoolExecutor(max_workers=5) as pool:
    futures = [pool.submit(download, name) for name in SECONDS]
    for future in as_completed(futures):
        print(future.result(), "is here")
