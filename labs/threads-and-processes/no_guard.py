"""Starts a process without the main-program guard."""

import sys
from concurrent.futures import ProcessPoolExecutor

from primes import count_primes

sys.tracebacklimit = 0  # leave the lines of files out of the report
print("the program starts")
with ProcessPoolExecutor(1) as pool:
    print(pool.submit(count_primes, (0, 100)).result())
