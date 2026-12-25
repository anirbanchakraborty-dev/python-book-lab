"""Keeps a short list in every box, the other answer to a collision."""

from hash_table import text_hash

boxes = [[] for box in range(8)]
for name in ["Leo", "Omar", "Rosa", "Ida", "Anna", "Eva"]:
    box = text_hash(name) % 8
    if name not in boxes[box]:
        boxes[box].append(name)
    print(f"{name:4} goes into box {box}, which now holds {boxes[box]}")

print()
for number, names in enumerate(boxes):
    print(number, " -> ".join([*names, "end"]))
