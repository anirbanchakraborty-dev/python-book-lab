"""Turns a leaning part of a tree, by moving two arrows and the top."""

from search_tree import SearchTree, draw, in_order


def rotate_left(node):
    """Lift the right child above a node, and return the new top."""
    child = node.right
    node.right = child.left  # the items between the two change sides
    child.left = node
    return child


tree = SearchTree([20, 10, 40, 30, 50, 60])
print(draw(tree.top))
print("height", tree.height(), "in order", in_order(tree.top))
print()
tree.top = rotate_left(tree.top)
print(draw(tree.top))
print("height", tree.height(), "in order", in_order(tree.top))
