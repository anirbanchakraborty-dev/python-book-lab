"""Visits every item of a tree in three orders."""

from search_tree import SearchTree, draw


def before(node):
    """The node first, then its left part, then its right part."""
    if node is None:
        return []
    return [node.item] + before(node.left) + before(node.right)


def between(node):
    """The left part, then the node, then the right part."""
    if node is None:
        return []
    return between(node.left) + [node.item] + between(node.right)


def after(node):
    """The left part, then the right part, and the node last."""
    if node is None:
        return []
    return after(node.left) + after(node.right) + [node.item]


numbers = [50, 30, 70, 20, 40, 60, 80]
tree = SearchTree(numbers)
print(draw(tree.top))
print("node first:  ", before(tree.top))
print("node between:", between(tree.top))
print("node last:   ", after(tree.top))
print("between is sorted:", between(tree.top) == sorted(numbers))

copy = SearchTree(before(tree.top))
print("the first order builds the same tree:", draw(copy.top) == draw(tree.top))
