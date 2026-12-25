"""Chooses a method for four tasks, and measures the choice for one."""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

CHOICES = [
    ("ask 20 web sites for a page", "waits", "threads"),
    ("look for primes in four ranges", "computes", "processes"),
    ("add up 10 prices", "is short", "neither"),
    ("copy 50 files from a slow disk", "waits", "threads"),
]


def ask(number):
    """Stand in for a web site that takes a moment to answer."""
    time.sleep(0.1)
    return number


def in_turn():
    return [ask(number) for number in range(20)]


def in_threads():
    with ThreadPoolExecutor(10) as pool:
        return list(pool.map(ask, range(20)))


def in_processes():
    with ProcessPoolExecutor(10) as pool:
        return list(pool.map(ask, range(20)))


if __name__ == "__main__":
    for task, kind, method in CHOICES:
        print(f"{task:32} {kind:9} {method}")
    print("the 20 web sites, simulated")
    for work in [in_turn, in_threads, in_processes]:
        start = time.perf_counter()
        work()
        print(f"  {work.__name__:13} {time.perf_counter() - start:.2f} seconds")
