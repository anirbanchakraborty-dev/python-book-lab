"""Lets functools.cache keep the answers."""

from functools import cache


@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(90))
print(fibonacci.cache_info())
print(fibonacci(90))
print(fibonacci.cache_info())
