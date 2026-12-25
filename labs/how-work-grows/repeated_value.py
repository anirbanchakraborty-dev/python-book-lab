"""Counts the steps of three ways to find a repeated value in a list."""

import random

from counted import Counted, start_again
from tables import show


def every_pair(items):
    """Compare each item with all the later ones."""
    steps = 0
    for first in range(len(items)):
        for second in range(first + 1, len(items)):
            steps = steps + 1
            if items[first] == items[second]:
                return items[first], steps
    return None, steps


def sort_first(items):
    """Sort a copy, then compare each item with its neighbor."""
    start_again()
    in_order = sorted(Counted(item) for item in items)
    for place in range(1, len(in_order)):
        if in_order[place - 1] == in_order[place]:
            return in_order[place].value, Counted.compared
    return None, Counted.compared


def remember(items):
    """Look each item up in a set of the items already seen."""
    seen = set()
    steps = 0
    for item in items:
        steps = steps + 1
        if item in seen:
            return item, steps
        seen.add(item)
    return None, steps


ways = [every_pair, sort_first, remember]
tickets = [41, 17, 52, 17, 30]
for way in ways:
    print(way.__name__, "finds", way(tickets)[0])

print()
print("No value is repeated, the worst case")
source = random.Random(10)
rows = []
size = 8
while size <= 1024:
    numbers = source.sample(range(10 * size), size)
    rows.append([f"{size:,}", *[f"{way(numbers)[1]:,}" for way in ways]])
    size = size * 2
show(["Items", "Every pair", "Sort first", "Remember"], rows)
