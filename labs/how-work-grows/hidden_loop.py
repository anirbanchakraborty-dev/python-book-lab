"""Shows the loops hidden in two short lines, in and insert()."""

from counted import Counted, start_again
from tables import show


def once_each(items):
    """Return the items without repeats."""
    kept = []
    for item in items:
        if item not in kept:
            kept.append(item)
    return kept


def newest_first(items):
    """Return the items turned round, and how many items were moved."""
    turned = []
    moved = 0
    for item in items:
        moved = moved + len(turned)  # insert(0, ...) moves every item there
        turned.insert(0, item)
    return turned, moved


rows = []
for size in [10, 20, 40, 80, 1000]:
    start_again()
    once_each([Counted(number) for number in range(size)])
    moved = newest_first(range(size))[1]
    rows.append([f"{size:,}", f"{size:,}", f"{Counted.compared:,}", f"{moved:,}"])
show(["Items", "Rounds of the loop", "Comparisons by in", "Moves by insert"], rows)
