"""Removes an item by hand and closes the gap it leaves."""


def remove_at(boxes, used, place):
    """Take the item at a place out of the first used boxes."""
    if not 0 <= place < used:
        raise IndexError(f"there is no item {place}")
    removed = boxes[place]
    for box in range(place, used - 1):
        boxes[box] = boxes[box + 1]
        print(boxes, f" box {box + 1} copied to box {box}")
    boxes[used - 1] = None
    print(boxes, f" box {used - 1} emptied")
    return removed, used - 1


shelf = ["tea", "salt", "rice", "oil", None, None]
print(shelf)
removed, used = remove_at(shelf, 4, 1)
print("removed", removed, "and", used, "are left")
removed, used = remove_at(shelf, used, 2)
print("removed", removed, "and", used, "are left")
