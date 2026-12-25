"""Adds every item in front of the others, and counts what has to move."""

from growing_array import GrowingArray

for count in [4, 10, 100, 1000]:
    visitors = GrowingArray()
    for number in range(count):
        visitors.insert(0, number)
    print(f"{count:>5,} items: {visitors.moved:>7,} moved")
