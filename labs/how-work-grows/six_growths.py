"""Runs one small task of each growth and counts its steps."""

from tables import show


def first_item(size):
    """Read the first of the items: O(1)."""
    return 1


def halve(size):
    """Throw half of the items away until one is left: O(log n)."""
    steps = 0
    while size > 1:
        size = size // 2
        steps = steps + 1
    return steps


def read_all(size):
    """Read every item once: O(n)."""
    steps = 0
    for item in range(size):
        steps = steps + 1
    return steps


def halve_for_each(size):
    """Halve the items once for every item: O(n log n)."""
    steps = 0
    for item in range(size):
        steps = steps + halve(size)
    return steps


def fill_square(size):
    """Fill a square with as many rows and columns as items: O(n^2)."""
    steps = 0
    for row in range(size):
        for column in range(size):
            steps = steps + 1
    return steps


def every_choice(size):
    """Take or leave each item, and count every way to pack: O(2^n)."""
    if size == 0:
        return 1
    return every_choice(size - 1) + every_choice(size - 1)


tasks = [first_item, halve, read_all, halve_for_each, fill_square, every_choice]
rows = []
for size in [1, 2, 4, 8, 16]:
    rows.append([size, *[f"{task(size):,}" for task in tasks]])
show(["n", "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)"], rows)
