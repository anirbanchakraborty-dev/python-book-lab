"""Counts primes in four parts: in turn, in threads and in processes."""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from primes import PARTS, count_primes


def in_turn():
    return [count_primes(part) for part in PARTS]


def in_threads():
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(count_primes, PARTS))


def in_processes():
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(count_primes, PARTS))


if __name__ == "__main__":
    for work in [in_turn, in_threads, in_processes]:
        start = time.perf_counter()
        counts = work()
        seconds = time.perf_counter() - start
        print(f"{work.__name__:12} {seconds:5.2f} seconds, primes: {counts}")
