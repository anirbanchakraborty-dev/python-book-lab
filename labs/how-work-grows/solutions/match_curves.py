"""Matches counted steps to a growth by what one doubling does."""

# The steps of six programs for 8 items and for 16 items.
counted = {
    "A": (8, 16),
    "B": (64, 256),
    "C": (3, 4),
    "D": (256, 65536),
    "E": (5, 5),
    "F": (24, 64),
}


def growth(eight, sixteen):
    """Name the growth that fits the steps for 8 and for 16 items."""
    if sixteen == eight:
        return "O(1), nothing changes"
    if sixteen == eight + 1:
        return "O(log n), one step more"
    if sixteen == eight * 2:
        return "O(n), twice as many"
    if sixteen == eight * 4:
        return "O(n^2), four times as many"
    if sixteen == eight * eight:
        return "O(2^n), the number times itself"
    if sixteen == 16 * 4 and eight == 8 * 3:
        return "O(n log n), a little more than twice as many"
    return "none of the six"


for program, (eight, sixteen) in counted.items():
    print(program, f"{eight:>4} {sixteen:>6}", growth(eight, sixteen))
