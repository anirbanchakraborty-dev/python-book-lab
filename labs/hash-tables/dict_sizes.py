"""Watches a dictionary take more memory while keys are added."""

import sys

squares = {}
before = sys.getsizeof(squares)
print(f"{0:>4} keys: {before:>6} bytes")
for number in range(1, 201):
    squares[number] = number * number
    now = sys.getsizeof(squares)
    if now != before:
        print(f"{number:>4} keys: {now:>6} bytes")
        before = now
