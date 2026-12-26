"""Adds a million numbers from a list and from an array."""

import platform
import timeit

import numpy as np

COUNT = 1_000_000
numbers = list(range(COUNT))
values = np.array(numbers)


def loop_over_list():
    total = 0
    for number in numbers:
        total += number
    return total


def quickest(work):
    """Return the smallest of five times, in milliseconds."""
    return min(timeit.repeat(work, number=1, repeat=5)) * 1000


print("Python", platform.python_version(), "numpy", np.__version__)
print("the same total:", loop_over_list() == sum(numbers) == values.sum())
print(f"a loop over the list: {quickest(loop_over_list):7.2f} ms")
print(f"sum() of the list:    {quickest(lambda: sum(numbers)):7.2f} ms")
print(f"sum of the array:     {quickest(values.sum):7.2f} ms")
