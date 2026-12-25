"""Counts the steps of the same tasks in an array and in a linked list."""

from linked_list import LinkedList

SIZE = 1000


def array_insert(boxes, place, item):
    """Move the later items along, put the item in and return the moves."""
    boxes.append(None)
    moves = 0
    for box in range(len(boxes) - 1, place, -1):
        boxes[box] = boxes[box - 1]
        moves = moves + 1
    boxes[place] = item
    return moves


def report(task, array, linked):
    """Print one line of the table."""
    print(f"{task:28} {array:>6} {linked:>6}")


numbers = list(range(SIZE))
linked = LinkedList(range(SIZE))
print(f"{'task, with 1,000 items':28} {'array':>6} {'linked':>6}")

linked.read(500)
report("read item 500", 1, linked.followed)

moves = array_insert(numbers, 0, "new")
linked.add_first("new")
report("add in front", moves, linked.changed)

node = linked.find(500)
linked.changed = 0
linked.insert_after(node, "new")
moves = array_insert(numbers, numbers.index(500) + 1, "new")
report("insert behind a known item", moves, linked.changed)

linked.followed = 0
linked.find(999)
report("find the last item", numbers.index(999) + 1, linked.followed + 1)
report("arrows kept for each item", 1, 2)
print("Same items:", numbers == linked.to_list())
