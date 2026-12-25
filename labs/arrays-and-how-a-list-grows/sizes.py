"""Prints the size of a list each time it jumps while the list grows."""

import sys

ARROW = 8  # bytes in one arrow on a 64-bit computer

numbers = []
empty = sys.getsizeof(numbers)
size = empty
print("items  bytes  boxes for arrows")
print(f"{0:>5} {size:>6} {0:>6}")
for number in range(100):
    numbers.append(number)
    new_size = sys.getsizeof(numbers)
    if new_size != size:
        boxes = (new_size - empty) // ARROW
        print(f"{len(numbers):>5} {new_size:>6} {boxes:>6}")
        size = new_size
