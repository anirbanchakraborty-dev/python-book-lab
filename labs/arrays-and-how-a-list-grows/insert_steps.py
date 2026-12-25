"""Shows each move that makes room for an item in the middle."""

from fixed_array import FixedArray

shelf = FixedArray(6)
used = 4
for place, item in enumerate(["tea", "salt", "rice", "oil"]):
    shelf.write(place, item)
print(shelf)

wanted = 1
for box in range(used, wanted, -1):
    shelf.write(box, shelf.read(box - 1))
    print(shelf, f" box {box - 1} copied to box {box}")
shelf.write(wanted, "honey")
print(shelf, f" honey put in box {wanted}")
