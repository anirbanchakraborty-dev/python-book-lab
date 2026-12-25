"""Doubles the table before more than two thirds of its boxes are in use."""

from hash_table import HashTable


class GrowingTable(HashTable):
    """A table that never fills up."""

    def put(self, key, value):
        """Make room first, then write the pair."""
        if key not in self and (self.length + 1) * 3 > len(self.boxes) * 2:
            self.enlarge()
        super().put(key, value)

    def enlarge(self):
        """Put every pair into twice as many boxes, each at its new place."""
        pairs = [pair for pair in self.boxes if pair is not None]
        self.boxes = [None] * (len(self.boxes) * 2)
        self.length = 0
        for key, value in pairs:
            super().put(key, value)


rooms = GrowingTable()
for name in ["Leo", "Omar", "Rosa", "Ida", "Anna", "Eva"]:
    rooms.put(name, 1)
    print(len(rooms), "of", len(rooms.boxes), "|", rooms)

many = GrowingTable()
for number in range(1000):
    many.put(f"guest {number}", number)
print(len(many), "pairs in", len(many.boxes), "boxes")
print(all(many.get(f"guest {number}") == number for number in range(1000)))
