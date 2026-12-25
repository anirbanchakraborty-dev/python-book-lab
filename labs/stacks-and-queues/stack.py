"""A stack, which gives back the newest item first."""


class Stack:
    """Items on a pile. Only the top one can be reached."""

    def __init__(self):
        self._items = []

    def __len__(self):
        return len(self._items)

    def push(self, item):
        """Put an item on top."""
        self._items.append(item)

    def pop(self):
        """Take the top item away and return it."""
        if not self._items:
            raise IndexError("the stack is empty")
        return self._items.pop()

    def top(self):
        """Return the top item and leave it there."""
        if not self._items:
            raise IndexError("the stack is empty")
        return self._items[-1]

    def __str__(self):
        return "bottom [ " + " | ".join(str(item) for item in self._items) + " ] top"
