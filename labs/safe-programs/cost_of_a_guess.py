"""Measures one guess with a plain hash and with scrypt()."""

import hashlib
import timeit

from passwords import slow_hash

salt = bytes(16)


def plain():
    hashlib.sha256(salt + b"sunshine").digest()


def slow():
    slow_hash("sunshine", salt)


fast_time = min(timeit.repeat(plain, number=10_000, repeat=5)) / 10_000
slow_time = min(timeit.repeat(slow, number=1, repeat=5))
print(f"SHA-256: {1 / fast_time:12,.0f} guesses in a second")
print(f"scrypt:  {1 / slow_time:12,.0f} guesses in a second")
