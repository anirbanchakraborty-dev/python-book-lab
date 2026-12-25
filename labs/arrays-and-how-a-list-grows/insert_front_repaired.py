"""Adds every item at the end, and turns the order round once."""

from growing_array import GrowingArray


def turn_round(items):
    """Swap the ends, then the next two, and so on. Return the swaps."""
    swaps = 0
    left = 0
    right = len(items) - 1
    while left < right:
        held = items.read(left)
        items.write(left, items.read(right))
        items.write(right, held)
        swaps = swaps + 1
        left = left + 1
        right = right - 1
    return swaps


for count in [4, 10, 100, 1000]:
    visitors = GrowingArray()
    for number in range(count):
        visitors.append(number)
    swaps = turn_round(visitors)
    first = visitors.read(0)
    print(f"{count:>5,} items: {visitors.moved} moved, {swaps} swaps, first is {first}")
