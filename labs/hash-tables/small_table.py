"""Builds a table with eight boxes, and prints them after each addition."""


def text_hash(text):
    """Turn a text into one number, a letter at a time."""
    number = 0
    for letter in text:
        number = number * 31 + ord(letter)
    return number


def put(boxes, key, value):
    """Write a pair in the first free box from the key's own box onward."""
    box = text_hash(key) % len(boxes)
    path = [box]
    while boxes[box] is not None and boxes[box][0] != key:
        box = (box + 1) % len(boxes)  # after the last box comes box 0
        path.append(box)
    boxes[box] = (key, value)
    return path


def show(boxes):
    """Print the boxes in one line."""
    cells = []
    for number, pair in enumerate(boxes):
        cells.append(f"{number}:{'' if pair is None else pair[0]:4}")
    print(("    " + " ".join(cells)).rstrip())


rooms = {"Leo": 12, "Omar": 7, "Rosa": 31, "Ida": 20, "Anna": 4}
boxes = [None] * 8
show(boxes)
for name, room in rooms.items():
    path = put(boxes, name, room)
    print(f"{name}: hash {text_hash(name)}, box {path[0]}, looked at {path}")
    show(boxes)
