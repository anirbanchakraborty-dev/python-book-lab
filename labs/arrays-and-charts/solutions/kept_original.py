"""Finds a function that changes its caller's array, and repairs it."""

import numpy as np


def from_first_day_wrong(temperatures):
    """Return each difference from the first day, and spoil the array."""
    temperatures -= temperatures[0]
    return temperatures


def from_first_day(temperatures):
    """Return each difference from the first day in a new array."""
    return temperatures - temperatures[0]


for work in [from_first_day_wrong, from_first_day]:
    year = np.array([18, 25, 31, 22, 29, 16, 27])
    week_end = year[4:]
    print(work.__name__)
    print("   differences:", work(week_end))
    print("   the year afterwards:", year)
