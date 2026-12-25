"""Counts comparisons for three ways to keep the smallest item at hand."""

import random

from heap import Heap


def take_from_unsorted(items):
    """Look at every item for the smallest one. Return it and the count."""
    best = 0
    compared = 0
    for place in range(1, len(items)):
        compared = compared + 1
        if items[place] < items[best]:
            best = place
    items[best], items[-1] = items[-1], items[best]
    return items.pop(), compared


def add_to_sorted(items, item):
    """Walk from the end to the item's place. Return the count."""
    items.append(item)
    compared = 0
    place = len(items) - 1
    while place > 0:
        compared = compared + 1
        if items[place - 1] >= items[place]:
            break
        items[place - 1], items[place] = items[place], items[place - 1]
        place = place - 1
    return compared


chance = random.Random(5)
print("comparisons to add every item and take every item")
print(f"{'items':>6} {'unsorted':>9} {'sorted':>9} {'heap':>7}")
for size in [10, 100, 1000]:
    numbers = [int(chance.random() * 1_000_000) for turn in range(size)]
    expected = sorted(numbers)

    unsorted = list(numbers)
    first_count = 0
    taken = []
    while unsorted:
        item, compared = take_from_unsorted(unsorted)
        taken.append(item)
        first_count = first_count + compared
    assert taken == expected

    largest_first = []
    second_count = 0
    for number in numbers:
        second_count = second_count + add_to_sorted(largest_first, number)
    assert [largest_first.pop() for turn in range(size)] == expected

    heap = Heap(numbers)
    assert [heap.take() for turn in range(size)] == expected
    print(f"{size:>6,} {first_count:>9,} {second_count:>9,} {heap.compared:>7,}")
