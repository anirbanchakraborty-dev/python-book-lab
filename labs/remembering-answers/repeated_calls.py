"""Counts how often the same Fibonacci number is worked out."""

from collections import Counter

from tables import show

calls = Counter()


def fibonacci(n):
    calls[n] += 1
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("fibonacci(6) is", fibonacci(6))
for n in sorted(calls, reverse=True):
    print(f"  calls of fibonacci({n}): {calls[n]}")

rows = []
for n in [5, 10, 15, 20, 25]:
    calls.clear()
    value = fibonacci(n)
    rows.append([n, f"{value:,}", f"{sum(calls.values()):,}"])
show(["n", "Fibonacci number", "Calls"], rows)
