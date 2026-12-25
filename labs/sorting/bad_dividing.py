"""Always divides by the last card, which is bad for a sorted row."""

import random

from counted import count
from methods import last_place, quicksort
from tables import show


def by_the_last(cards):
    return quicksort(cards, last_place)


rows = []
for size in [100, 200, 400, 800]:
    in_order = list(range(size))
    mixed = list(in_order)
    random.seed(68)
    random.shuffle(mixed)
    rows.append(
        [
            size,
            f"{count(by_the_last, mixed):,}",
            f"{count(by_the_last, in_order):,}",
            f"{count(quicksort, in_order):,}",
        ]
    )
show(["Cards", "Last card, shuffled", "Last card, sorted", "Middle card, sorted"], rows)

try:
    by_the_last(list(range(5000)))
except RecursionError as error:
    print("5,000 sorted cards, last card:", type(error).__name__)
print("5,000 sorted cards, middle card:", quicksort(range(5000)) == list(range(5000)))
