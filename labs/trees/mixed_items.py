"""Adds the same numbers in a mixed order, and with the middle one first."""

import math
import random

from search_tree import SearchTree, draw


def middle_first(items):
    """Return sorted items so that every part starts with its middle one."""
    if not items:
        return []
    middle = len(items) // 2
    first = middle_first(items[:middle])
    second = middle_first(items[middle + 1 :])
    return [items[middle]] + first + second


print(middle_first([1, 2, 3, 4, 5, 6, 7]))
print(draw(SearchTree(middle_first([1, 2, 3, 4, 5, 6, 7])).top))
print()

chance = random.Random(3)
print(f"{'items':>7} {'sorted':>7} {'mixed':>6} {'middle first':>13} {'log2':>6}")
for size in [10, 100, 1000]:
    items = list(range(size))
    in_order = SearchTree(items).height()
    best = SearchTree(middle_first(items)).height()
    chance.shuffle(items)
    mixed = SearchTree(items).height()
    print(f"{size:>7,} {in_order:>7} {mixed:>6} {best:>13} {math.log2(size):>6.1f}")
