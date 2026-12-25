"""Does the same two tasks without a hidden loop."""

from counted import Counted, start_again
from tables import show


def once_each(items):
    """Return the items without repeats, with a set to ask."""
    kept = []
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            kept.append(item)
    return kept


def newest_first(items):
    """Add each item at the end, and turn the list round once."""
    turned = []
    for item in items:
        turned.append(item)
    turned.reverse()
    return turned


print(once_each([3, 1, 3, 2, 1]))
print(newest_first([1, 2, 3]))
print()
rows = []
for size in [10, 20, 40, 80, 1000]:
    start_again()
    once_each([Counted(number) for number in range(size)])
    rows.append([f"{size:,}", f"{Counted.compared:,}", f"{Counted.hashed:,}"])
show(["Items", "Comparisons", "Hashes"], rows)
