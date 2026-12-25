"""An array with a fixed number of boxes, which can only be read and filled."""


class FixedArray:
    """A row of boxes. Their number never changes."""

    def __init__(self, size):
        self._boxes = [None] * size

    def __len__(self):
        return len(self._boxes)

    def _check(self, place):
        if not 0 <= place < len(self._boxes):
            raise IndexError(f"there is no box {place}")

    def read(self, place):
        """Return what is in a box."""
        self._check(place)
        return self._boxes[place]

    def write(self, place, item):
        """Put an item in a box, over what was there."""
        self._check(place)
        self._boxes[place] = item

    def __str__(self):
        cells = [" " if item is None else str(item) for item in self._boxes]
        return "[ " + " | ".join(cells) + " ]"
