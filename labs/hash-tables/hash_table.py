"""A hash table that looks in the next box when a box is taken."""


def text_hash(text):
    """Turn a text into one number, a letter at a time."""
    number = 0
    for letter in text:
        number = number * 31 + ord(letter)
    return number


class HashTable:
    """Pairs of a key and a value. It counts the boxes it looks into."""

    def __init__(self, size=8, make_hash=text_hash):
        self.boxes = [None] * size
        self.make_hash = make_hash
        self.length = 0
        self.looks = 0

    def __len__(self):
        return self.length

    def _search(self, key):
        """Return the box of a key, or the empty box where the search ends."""
        size = len(self.boxes)
        box = self.make_hash(key) % size
        for step in range(size):
            self.looks = self.looks + 1
            if self.boxes[box] is None or self.boxes[box][0] == key:
                return box
            box = (box + 1) % size
        return None  # every box is taken, and none holds the key

    def put(self, key, value):
        """Write a value under a key, new or old."""
        box = self._search(key)
        if box is None:
            raise OverflowError("the table is full")
        if self.boxes[box] is None:
            self.length = self.length + 1
        self.boxes[box] = (key, value)

    def get(self, key):
        """Return the value of a key."""
        box = self._search(key)
        if box is None or self.boxes[box] is None:
            raise KeyError(key)
        return self.boxes[box][1]

    def __contains__(self, key):
        box = self._search(key)
        return box is not None and self.boxes[box] is not None

    def __str__(self):
        cells = []
        for number, pair in enumerate(self.boxes):
            cells.append(f"{number}:{'' if pair is None else pair[0]}")
        return " ".join(cells)
