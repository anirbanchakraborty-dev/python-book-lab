"""Finds numbers in a search tree and prints each comparison."""

from search_tree import SearchTree, draw


def find(tree, wanted):
    """Walk down from the top, a step to the left or right each time."""
    node = tree.top
    while node is not None:
        if wanted == node.item:
            print(f"  {wanted} is here")
            return
        if wanted < node.item:
            print(f"  {wanted} < {node.item}, go left")
            node = node.left
        else:
            print(f"  {wanted} > {node.item}, go right")
            node = node.right
    print(f"  nothing here, so {wanted} is not in the tree")


tree = SearchTree([50, 30, 70, 20, 40, 60, 80])
print(draw(tree.top))
for wanted in [60, 45]:
    print("find", wanted)
    find(tree, wanted)
