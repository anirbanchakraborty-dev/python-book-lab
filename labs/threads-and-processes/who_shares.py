"""Shows that threads share the values of a program and processes do not."""

import os
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

basket = []


def add(item):
    """Add to the basket, and return the number of the process."""
    basket.append(item)
    return os.getpid()


if __name__ == "__main__":
    here = os.getpid()
    with ThreadPoolExecutor(1) as pool:
        place = pool.submit(add, "tea").result()
    print("thread:  in this process:", place == here, "basket:", basket)
    with ProcessPoolExecutor(1) as pool:
        place = pool.submit(add, "milk").result()
    print("process: in this process:", place == here, "basket:", basket)
