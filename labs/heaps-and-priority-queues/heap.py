"""A heap in a plain list. No item is larger than the two below it."""


class Heap:
    """The smallest item is always at place 0. It counts its comparisons."""

    def __init__(self, items=()):
        self.items = []
        self.compared = 0
        for item in items:
            self.add(item)

    def __len__(self):
        return len(self.items)

    def _smaller(self, first, second):
        """Return whether the item at one place is smaller than at another."""
        self.compared = self.compared + 1
        return self.items[first] < self.items[second]

    def _swap(self, first, second):
        """Let the items at two places change places."""
        items = self.items
        items[first], items[second] = items[second], items[first]

    def rise(self, place):
        """Move an item up while it is smaller than the one above it."""
        while place > 0:
            above = (place - 1) // 2
            if not self._smaller(place, above):
                break
            self._swap(place, above)
            place = above

    def sink(self, place):
        """Move an item down while one of the two below it is smaller."""
        while True:
            left = 2 * place + 1
            right = left + 1
            if left >= len(self.items):
                break
            child = left
            if right < len(self.items) and self._smaller(right, left):
                child = right
            if not self._smaller(child, place):
                break
            self._swap(place, child)
            place = child

    def add(self, item):
        """Put an item at the end, and let it rise."""
        self.items.append(item)
        self.rise(len(self.items) - 1)

    def take(self):
        """Take the smallest item. The last one fills its place and sinks."""
        if not self.items:
            raise IndexError("the heap is empty")
        smallest = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self.sink(0)
        return smallest


def draw(items):
    """Return a drawing of the levels, for items of at most two signs."""
    levels = len(items).bit_length()
    lines = []
    start = 0
    for level in range(levels):
        gap = 4 * 2 ** (levels - level - 1)
        line = ""
        for item in items[start : 2 * start + 1]:
            line = line + str(item).center(gap)
        lines.append(line.rstrip())
        start = 2 * start + 1
    return "\n".join(lines)
