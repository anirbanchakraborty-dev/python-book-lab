"""Finds the address of any box with one multiplication and one addition."""

START = 4000  # the address of the first box, chosen for the drawing
WIDTH = 8  # bytes in one box

temperatures = [21, 19, 24, 18, 22]


def address(place):
    """Return where the box at a place begins."""
    return START + place * WIDTH


for place in range(len(temperatures)):
    print(f"box {place}: {START} + {place} * {WIDTH} = {address(place)}")

print()
print("box 3 of 5 or box 3 of 5,000,000: the same two steps")
print("box 4,999,999 is at", f"{address(4_999_999):,}")
