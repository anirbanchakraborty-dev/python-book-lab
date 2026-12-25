"""Counts the moves when a queue is kept in the boxes of an array."""


def leave(line):
    """Take the first item, and move each later one a box forward."""
    first = line[0]
    moves = 0
    for box in range(1, len(line)):
        line[box - 1] = line[box]
        moves = moves + 1
    line.pop()
    return first, moves


line = ["Anna", "Omar", "Leo", "Maya"]
while line:
    name, moves = leave(line)
    print(name, "leaves,", moves, "moved,", line)

print()
for size in [10, 100, 1000]:
    line = list(range(size))
    total = 0
    while line:
        total = total + leave(line)[1]
    print(f"{size:>5,} served, {total:>7,} moved")
