"""Compares ten items made at once with ten items added one by one."""

import sys

empty = sys.getsizeof([])


def boxes(items):
    """Return how many arrows the list has room for."""
    return (sys.getsizeof(items) - empty) // 8


at_once = [0] * 10
one_by_one = []
for number in range(10):
    one_by_one.append(0)
print("equal:", at_once == one_by_one)
print("made at once:", boxes(at_once), "boxes")
print("one by one:  ", boxes(one_by_one), "boxes")
at_once.append(0)
print("one more:    ", boxes(at_once), "boxes")
