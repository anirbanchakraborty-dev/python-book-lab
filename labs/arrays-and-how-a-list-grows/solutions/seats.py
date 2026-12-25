"""Keeps the rows of a theater in one array, and finds each seat by its place."""

ROWS = 3
SEATS = 4

boxes = ["."] * (ROWS * SEATS)


def place(row, seat):
    """Return the box of a seat. Rows and seats are counted from 0."""
    if not (0 <= row < ROWS and 0 <= seat < SEATS):
        raise IndexError(f"there is no seat {seat} in row {row}")
    return row * SEATS + seat


boxes[place(0, 3)] = "A"
boxes[place(2, 1)] = "B"
print("".join(boxes))
for row in range(ROWS):
    print(" ".join(boxes[place(row, seat)] for seat in range(SEATS)))
print("B is in box", boxes.index("B"), "and", divmod(boxes.index("B"), SEATS))
try:
    place(0, 4)
except IndexError as error:
    print("Refused:", error)
