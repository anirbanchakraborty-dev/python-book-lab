"""Finds the most looks that halving needs as the list grows."""

from tables import show

rows = []
for numbers in [1, 10, 100, 1000, 2000, 4000, 1000000, 1000000000]:
    looks = 0
    left = numbers
    while left > 0:
        looks += 1
        left //= 2
    rows.append([f"{numbers:,}", f"{numbers:,}", looks])
show(["Numbers", "From the start, at most", "By halving, at most"], rows)
