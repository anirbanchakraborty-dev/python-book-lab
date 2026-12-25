"""Works out how many steps each growth needs for larger lists."""

import math

from tables import show

rows = []
for size in [10, 100, 1000]:
    log = math.log2(size)
    choices = 2**size
    if choices > 1_000_000:
        choices = f"a number of {len(str(choices))} digits"
    rows.append([size, round(log), size, round(size * log), size * size, choices])
show(["n", "log n", "n", "n log n", "n^2", "2^n"], rows)
