"""An array that moves to a larger one when its boxes run out."""

from fixed_array import FixedArray


class GrowingArray:
    """Items in order, in a fixed array that is replaced when it is full."""

    def __init__(self):
        self._array = FixedArray(1)
        self._used = 0
        self.copied = 0  # items copied to a larger array
        self.moved = 0  # items moved along to make or close a gap

    def __len__(self):
        return self._used

    def room(self):
        """Return how many boxes there are, used or not."""
        return len(self._array)

    def _check(self, place):
        if not 0 <= place < self._used:
            raise IndexError(f"there is no item {place}")

    def read(self, place):
        """Return the item at a place."""
        self._check(place)
        return self._array.read(place)

    def write(self, place, item):
        """Replace the item at a place."""
        self._check(place)
        self._array.write(place, item)

    def _move_to(self, size):
        """Copy every item to a new array with another number of boxes."""
        larger = FixedArray(size)
        for place in range(self._used):
            larger.write(place, self._array.read(place))
            self.copied = self.copied + 1
        self._array = larger

    def append(self, item):
        """Add an item after the last one."""
        if self._used == self.room():
            self._move_to(2 * self.room())
        self._array.write(self._used, item)
        self._used = self._used + 1

    def insert(self, place, item):
        """Add an item at a place, after moving the later ones along."""
        if not 0 <= place <= self._used:
            raise IndexError(f"there is no place {place}")
        if self._used == self.room():
            self._move_to(2 * self.room())
        for box in range(self._used, place, -1):
            self._array.write(box, self._array.read(box - 1))
            self.moved = self.moved + 1
        self._array.write(place, item)
        self._used = self._used + 1

    def __str__(self):
        return str(self._array)
