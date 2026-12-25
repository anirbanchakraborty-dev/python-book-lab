"""Counts the primes with four interpreters in one process."""

import time
from concurrent.futures import InterpreterPoolExecutor

from primes import PARTS, count_primes

if __name__ == "__main__":
    start = time.perf_counter()
    with InterpreterPoolExecutor(4) as pool:
        counts = list(pool.map(count_primes, PARTS))
    seconds = time.perf_counter() - start
    print(f"interpreters {seconds:5.2f} seconds, primes: {counts}")
