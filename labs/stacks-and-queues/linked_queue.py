"""A queue, which gives back the oldest item first."""


class Node:
    """One item, and an arrow to the one that came after it."""

    def __init__(self, item):
        self.item = item
        self.next = None


class LinkedQueue:
    """Items in a line, with one arrow to the first and one to the last."""

    def __init__(self):
        self._first = None
        self._last = None
        self._length = 0

    def __len__(self):
        return self._length

    def join(self, item):
        """Put an item at the end of the line."""
        node = Node(item)
        if self._last is None:
            self._first = node
        else:
            self._last.next = node
        self._last = node
        self._length = self._length + 1

    def leave(self):
        """Take the first item out of the line and return it."""
        if self._first is None:
            raise IndexError("the queue is empty")
        node = self._first
        self._first = node.next
        if self._first is None:
            self._last = None
        self._length = self._length - 1
        return node.item

    def __str__(self):
        text = "first "
        node = self._first
        while node is not None:
            text = text + str(node.item) + " -> "
            node = node.next
        return text + "end"
