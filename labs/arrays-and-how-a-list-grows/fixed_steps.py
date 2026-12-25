"""Fills an array of four boxes, and asks for a fifth."""

from fixed_array import FixedArray

shelf = FixedArray(4)
print(shelf)
shelf.write(0, "tea")
print(shelf)
shelf.write(3, "salt")
print(shelf)
print(shelf.read(3), len(shelf))
try:
    shelf.write(4, "rice")
except IndexError as error:
    print("Refused:", error)
