"""Chooses a method for a sorted list to which one late card is added."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from counted import count  # noqa: E402
from methods import insertion_sort, merge_sort, quicksort, selection_sort  # noqa: E402

lists = {
    "10 is added at the end of 1,000 even numbers": [*range(0, 2000, 2), 10],
    "1,990 is added at the end": [*range(0, 2000, 2), 1990],
}
for name, values in lists.items():
    print(name)
    for method in [selection_sort, insertion_sort, merge_sort, quicksort, sorted]:
        print(f"  {method.__name__}: {count(method, values):,}")
