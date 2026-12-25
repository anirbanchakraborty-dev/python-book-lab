"""Takes the items out of a list and prints when it gives boxes back."""

import sys

empty = sys.getsizeof([])
numbers = []
for number in range(1000):
    numbers.append(number)

size = sys.getsizeof(numbers)
print("items  boxes")
print(f"{len(numbers):>5} {(size - empty) // 8:>6}")
while numbers:
    numbers.pop()
    new_size = sys.getsizeof(numbers)
    if new_size != size:
        print(f"{len(numbers):>5} {(new_size - empty) // 8:>6}")
        size = new_size
