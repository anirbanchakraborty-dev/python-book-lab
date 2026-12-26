"""Shows what one kind of number for the whole array means."""

import numpy as np

print(np.array([1, 2, 3]).dtype.kind, "is the letter for whole numbers")
print(np.array([1, 2.5, 3]), "has one kind, so 1 became 1.")

cups = np.array([4, 6, 8])
cups[0] = 5.9
print("5.9 put among whole numbers:", cups)

small = np.array([200, 250], dtype=np.uint8)
print("one byte for a number:", small.itemsize)
print("200 + 100 and 250 + 100 in one byte:", small + np.uint8(100))
print("the same with 256 taken off by hand:", 200 + 100 - 256, 250 + 100 - 256)
