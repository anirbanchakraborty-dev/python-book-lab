"""Counts the ways to climb stairs one, two or three steps at a time."""

from functools import cache


@cache
def ways(steps):
    """Return the ways from the top down, with the answers kept."""
    if steps < 0:
        return 0
    if steps == 0:
        return 1
    return ways(steps - 1) + ways(steps - 2) + ways(steps - 3)


def ways_table(steps):
    """Return the ways for every number of steps, from 0 up."""
    table = [1]
    for step in range(1, steps + 1):
        table.append(sum(table[max(0, step - 3) : step]))
    return table


print("0 to 10 steps:", ways_table(10))
print("30 steps:", f"{ways(30):,}", ways(30) == ways_table(30)[30])
