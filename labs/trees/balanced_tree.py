"""Adds sorted numbers to a tree that turns every part that leans too far."""

from search_tree import draw


class Node:
    """An item, its two arrows, and the height of the part below it."""

    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None
        self.height = 0


def height(node):
    """Return the height of a part, -1 when there is none."""
    return -1 if node is None else node.height


def measure(node):
    """Work out the height of a node from its two children."""
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_left(node):
    """Lift the right child, and return the new top."""
    child = node.right
    node.right, child.left = child.left, node
    measure(node)
    measure(child)
    return child


def rotate_right(node):
    """Lift the left child, and return the new top."""
    child = node.left
    node.left, child.right = child.right, node
    measure(node)
    measure(child)
    return child


def add(node, item):
    """Add an item below a node. Return the top of this part afterwards."""
    if node is None:
        return Node(item)
    if item < node.item:
        node.left = add(node.left, item)
    elif item > node.item:
        node.right = add(node.right, item)
    measure(node)
    if height(node.right) - height(node.left) > 1:
        if height(node.right.left) > height(node.right.right):
            node.right = rotate_right(node.right)
        return rotate_left(node)
    if height(node.left) - height(node.right) > 1:
        if height(node.left.right) > height(node.left.left):
            node.left = rotate_left(node.left)
        return rotate_right(node)
    return node


if __name__ == "__main__":
    top = None
    for number in range(1, 8):
        top = add(top, number)
        print(f"add {number}, height {top.height}")
        print(draw(top))
        print()

    top = None
    for number in range(1000):
        top = add(top, number)
    print("1,000 sorted numbers, height", top.height)
