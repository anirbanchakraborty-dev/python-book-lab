"""A binary search tree: smaller items to the left, larger ones to the right."""


class Node:
    """One item, with an arrow to the left and one to the right."""

    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None


class SearchTree:
    """Different items that can be compared. It counts the nodes it visits."""

    def __init__(self, items=()):
        self.top = None
        self.visited = 0
        for item in items:
            self.add(item)

    def path(self, item):
        """Return the items met on the way to an item, or to its free place."""
        met = []
        node = self.top
        while node is not None:
            met.append(node.item)
            if item == node.item:
                break
            node = node.left if item < node.item else node.right
        return met

    def __contains__(self, item):
        node = self.top
        while node is not None:
            self.visited = self.visited + 1
            if item == node.item:
                return True
            if item < node.item:
                node = node.left
            else:
                node = node.right
        return False

    def add(self, item):
        """Hang an item on its free place. Return False if it is there already."""
        if self.top is None:
            self.top = Node(item)
            return True
        node = self.top
        while item != node.item:
            if item < node.item:
                if node.left is None:
                    node.left = Node(item)
                    return True
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(item)
                    return True
                node = node.right
        return False

    def height(self):
        """Return the steps from the top to the deepest item, -1 for no items."""
        steps = -1
        level = [] if self.top is None else [self.top]
        while level:
            steps = steps + 1
            below = []
            for node in level:
                for child in (node.left, node.right):
                    if child is not None:
                        below.append(child)
            level = below
        return steps


def in_order(node):
    """Return the items below a node: left part, the node, right part."""
    if node is None:
        return []
    return in_order(node.left) + [node.item] + in_order(node.right)


def draw(node):
    """Return a drawing in which every item has a column of its own."""
    columns = {item: place for place, item in enumerate(in_order(node))}
    lines = []
    level = [] if node is None else [node]
    while level:
        line = ""
        below = []
        for found in level:
            line = line.ljust(columns[found.item] * 3) + str(found.item)
            for child in (found.left, found.right):
                if child is not None:
                    below.append(child)
        lines.append(line)
        level = below
    return "\n".join(lines)
