"""Starts a process without the main-program guard."""

from concurrent.futures import ProcessPoolExecutor

from primes import count_primes

print("the program starts")
with ProcessPoolExecutor(1) as pool:
    print(pool.submit(count_primes, (0, 100)).result())
