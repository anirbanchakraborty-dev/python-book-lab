"""Compares 100 steps for each item with n steps for each item."""

from tables import show

rows = []
for size in [10, 50, 100, 200, 1000, 10000]:
    linear = 100 * size
    quadratic = size * size
    if linear < quadratic:
        better = "100 n"
    elif quadratic < linear:
        better = "n^2"
    else:
        better = "neither"
    rows.append([f"{size:,}", f"{linear:,}", f"{quadratic:,}", better])
show(["n", "100 n", "n^2", "Fewer steps"], rows)
