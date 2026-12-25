"""Finds the smallest and the largest item by going one way only."""

from search_tree import SearchTree


def smallest(tree):
    """Go left until there is no further node to the left."""
    if tree.top is None:
        raise ValueError("an empty tree has no smallest item")
    node = tree.top
    while node.left is not None:
        node = node.left
    return node.item


def largest(tree):
    """Go right until there is no further node to the right."""
    if tree.top is None:
        raise ValueError("an empty tree has no largest item")
    node = tree.top
    while node.right is not None:
        node = node.right
    return node.item


tree = SearchTree([50, 30, 70, 40, 35, 60, 80])
print(smallest(tree), largest(tree))
print(smallest(SearchTree([7])), largest(SearchTree([7])))
try:
    smallest(SearchTree())
except ValueError as error:
    print("Refused:", error)
