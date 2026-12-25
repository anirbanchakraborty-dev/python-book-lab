"""Counts the comparisons of the four methods and of Python's own."""

import random

from counted import count
from methods import insertion_sort, merge_sort, quicksort, selection_sort
from tables import show

METHODS = {
    "selection": selection_sort,
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quicksort": quicksort,
    "sorted()": sorted,
}


def shuffled(size):
    cards = list(range(size))
    random.seed(68)
    random.shuffle(cards)
    return cards


def nearly_sorted(size):
    """Return a sorted list in which 10 pairs of neighbors are swapped."""
    cards = list(range(size))
    for place in range(0, size, size // 10):
        cards[place], cards[place + 1] = cards[place + 1], cards[place]
    return cards


cards = [7, 2, 9, 4, 8, 1, 6, 3]
print("the row of eight cards")
show(
    ["Method", "Comparisons"],
    [[name, count(way, cards)] for name, way in METHODS.items()],
)

print()
print("shuffled cards")
rows = []
for size in [250, 500, 1000]:
    rows.append(
        [size, *(f"{count(way, shuffled(size)):,}" for way in METHODS.values())]
    )
show(["Cards", *METHODS], rows)

print()
print("1,000 cards")
orders = {
    "shuffled": shuffled(1000),
    "sorted": list(range(1000)),
    "nearly sorted": nearly_sorted(1000),
    "largest first": list(range(999, -1, -1)),
}
rows = []
for name, values in orders.items():
    rows.append([name, *(f"{count(way, values):,}" for way in METHODS.values())])
show(["Order", *METHODS], rows)
