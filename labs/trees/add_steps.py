"""Adds seven numbers to a search tree and draws it after each one."""

from search_tree import SearchTree, draw

tree = SearchTree()
for number in [50, 30, 70, 20, 40, 60, 80]:
    path = tree.path(number)
    tree.add(number)
    print(f"add {number}, past {path}")
    print(draw(tree.top))
    print()
print("add 40 again:", tree.add(40))
