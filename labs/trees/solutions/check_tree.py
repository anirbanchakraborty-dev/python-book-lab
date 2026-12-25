"""Checks whether a tree really is a search tree."""

from search_tree import Node, SearchTree, draw, in_order


def children_fit(node):
    """Compare each node with its own children only, which is not enough."""
    if node is None:
        return True
    if node.left is not None and node.left.item >= node.item:
        return False
    if node.right is not None and node.right.item <= node.item:
        return False
    return children_fit(node.left) and children_fit(node.right)


def is_search_tree(node):
    """Return whether the items, read in order, always grow."""
    items = in_order(node)
    return all(first < second for first, second in zip(items, items[1:]))


tree = SearchTree([50, 30, 70, 20])
print(children_fit(tree.top), is_search_tree(tree.top))
tree.top.left.right = Node(60)  # larger than 30, but left of 50
print(draw(tree.top))
print(children_fit(tree.top), is_search_tree(tree.top))
print("60 found:", 60 in tree)
