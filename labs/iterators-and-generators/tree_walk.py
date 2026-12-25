"""Visits a search tree in order without building a list."""

from search_tree import SearchTree, draw


def in_order(node):
    """Give the left part, then the node, then the right part."""
    if node is None:
        return
    yield from in_order(node.left)
    print(f"    at {node.item}")
    yield node.item
    yield from in_order(node.right)


tree = SearchTree()
for number in [50, 30, 70, 20, 40, 60, 80]:
    tree.add(number)
print(draw(tree.top))

print("The first item above 35")
for item in in_order(tree.top):
    if item > 35:
        print("found", item)
        break

print("Every item")
print(list(in_order(tree.top)))
