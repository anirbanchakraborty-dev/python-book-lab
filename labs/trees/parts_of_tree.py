"""Builds the same tree from objects, and names the parts of it."""


class Node:
    """A name, and the nodes directly below it."""

    def __init__(self, name, children=()):
        self.name = name
        self.children = list(children)


def describe(node, parent="none", depth=0):
    """Print what each node is, from the top down."""
    kind = "leaf" if not node.children else f"children: {len(node.children)}"
    label = "  " * depth + node.name
    print(f"{label:16} depth {depth}  parent {parent:8} {kind}")
    for child in node.children:
        describe(child, node.name, depth + 1)


def count(node):
    """Return how many nodes there are from this one down."""
    total = 1
    for child in node.children:
        total = total + count(child)
    return total


garden = Node("garden", [Node("photos", [Node("list.txt")]), Node("plan.txt")])
recipes = Node("recipes", [Node("bread.txt"), Node("soup.txt")])
home = Node("home", [garden, recipes, Node("tasks.txt")])

describe(home)
print(count(home), "nodes, so", count(home) - 1, "lines join them")
print("the subtree of garden has", count(garden), "nodes")
