"""Finds all items in a range, and leaves out the parts that cannot help."""

from search_tree import SearchTree

visited = []


def in_range(node, low, high):
    """Return the items from low to high, both included, in order."""
    if node is None:
        return []
    visited.append(node.item)
    found = []
    if low < node.item:
        found = found + in_range(node.left, low, high)
    if low <= node.item <= high:
        found.append(node.item)
    if node.item < high:
        found = found + in_range(node.right, low, high)
    return found


tree = SearchTree([50, 30, 70, 20, 40, 60, 80])
for low, high in [(35, 60), (0, 100), (41, 49), (90, 99)]:
    visited.clear()
    print(low, "to", high, in_range(tree.top, low, high), "visited", visited)
