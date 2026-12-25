"""A linked list that counts the arrows it follows and the arrows it changes."""


class Node:
    """One item, and an arrow to the next node or None."""

    def __init__(self, item, following=None):
        self.item = item
        self.next = following


class LinkedList:
    """Items in order. The list itself keeps one arrow, to the first node."""

    def __init__(self, items=()):
        self.first = None
        self.followed = 0
        self.changed = 0
        last = None
        for item in items:
            node = Node(item)
            if last is None:
                self.first = node
            else:
                last.next = node
            last = node

    def add_first(self, item):
        """Put an item in front of all the others."""
        self.first = Node(item, self.first)
        self.changed = self.changed + 2

    def find(self, item):
        """Return the first node with an item, or None."""
        node = self.first
        while node is not None:
            if node.item == item:
                return node
            node = node.next
            self.followed = self.followed + 1
        return None

    def read(self, place):
        """Return the item at a place, counted from 0."""
        node = self.first
        for step in range(place):
            if node is None:
                break
            node = node.next
            self.followed = self.followed + 1
        if node is None or place < 0:
            raise IndexError(f"there is no item {place}")
        return node.item

    def insert_after(self, node, item):
        """Put an item behind a node of this list."""
        node.next = Node(item, node.next)
        self.changed = self.changed + 2

    def remove(self, item):
        """Take out the first node with an item. Return whether there was one."""
        before = None
        node = self.first
        while node is not None and node.item != item:
            before = node
            node = node.next
            self.followed = self.followed + 1
        if node is None:
            return False
        if before is None:
            self.first = node.next
        else:
            before.next = node.next
        self.changed = self.changed + 1
        return True

    def reverse(self):
        """Turn every arrow round, so that the last item becomes the first."""
        before = None
        node = self.first
        while node is not None:
            after = node.next
            node.next = before
            before = node
            node = after
            self.changed = self.changed + 1
        self.first = before

    def to_list(self):
        """Return the items in a Python list."""
        items = []
        node = self.first
        while node is not None:
            items.append(node.item)
            node = node.next
        return items

    def __str__(self):
        return " -> ".join([*[str(item) for item in self.to_list()], "end"])
