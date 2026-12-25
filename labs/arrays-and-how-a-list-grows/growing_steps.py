"""Shows a growing array after each item, and a Python list beside it."""

from growing_array import GrowingArray

shelf = GrowingArray()
ready = []
print(shelf)
for item in ["tea", "salt", "rice", "oil", "flour"]:
    before = shelf.copied
    shelf.append(item)
    ready.append(item)
    copied = shelf.copied - before
    note = f"  after copying {copied}" if copied else ""
    print(f"{shelf}{note}")

shelf.write(1, "sugar")
ready[1] = "sugar"
print(shelf)
print("Boxes:", shelf.room(), "used:", len(shelf), "copied in all:", shelf.copied)
print("Same as the list:", [shelf.read(place) for place in range(len(shelf))] == ready)
