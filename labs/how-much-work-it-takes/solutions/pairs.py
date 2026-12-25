"""Counts the comparisons when each guest is compared with the later ones."""

for guests in [5, 30, 60]:
    comparisons = 0
    for first in range(guests):
        for second in range(first + 1, guests):
            comparisons = comparisons + 1
    print(guests, "guests,", comparisons, "comparisons")
