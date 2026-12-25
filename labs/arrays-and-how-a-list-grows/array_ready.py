"""Uses Python's own array, which keeps the numbers themselves in its boxes."""

from array import array

steps = array("q", [6200, 8150, 4900])
steps.append(7300)
print(steps)
print("bytes in one box:", steps.itemsize)
print("bytes in all boxes:", len(steps.tobytes()))
print("box 2 begins", 2 * steps.itemsize, "bytes after the first")

try:
    steps.append("many")
except TypeError as error:
    print("TypeError:", error)
