"""Finds the height of a tree by recursion."""

from search_tree import SearchTree, draw


def height(node):
    """Return the steps from a node to the deepest item below it."""
    if node is None:
        return -1  # so that a node without children gets 0
    return 1 + max(height(node.left), height(node.right))


for items in [[], [50], [50, 30, 70], [50, 30, 70, 20, 25]]:
    tree = SearchTree(items)
    print(draw(tree.top) or "no items")
    found = height(tree.top)
    print("height", found, "same as the loop:", tree.height() == found)
