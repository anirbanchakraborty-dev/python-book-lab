def pack(bottles):
    """Return the crates, boxes and single bottles that hold an order."""
    boxes, bottles = divmod(bottles, 6)
    crates, boxes = divmod(boxes, 4)
    return crates, boxes, bottles


assert pack(5) == (0, 0, 5)
assert pack(24) == (1, 0, 0)
crates, boxes, bottles = pack(113)
print(f"{crates} crates, {boxes} boxes and {bottles} bottles")
