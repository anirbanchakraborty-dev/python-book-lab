"""Removes a key, first by emptying its box, then by leaving a mark."""

from hash_table import HashTable

REMOVED = ("(removed)", None)  # no name in the table looks like this


class TableWithRemove(HashTable):
    """A table in which a removed pair leaves a mark behind."""

    def remove(self, key):
        """Replace the pair of a key by the mark."""
        box = self._search(key)
        if box is None or self.boxes[box] is None:
            raise KeyError(key)
        self.boxes[box] = REMOVED
        self.length = self.length - 1


def filled(kind):
    """Return a table with three names, two of which want box 6."""
    table = kind()
    for name in ["Leo", "Omar", "Ida"]:
        table.put(name, 1)
    return table


table = filled(HashTable)
print(table)
table.boxes[7] = None
print(table)
print("box 7 emptied, Ida found:", "Ida" in table)

print()
table = filled(TableWithRemove)
table.remove("Omar")
print(table)
print("Omar found:", "Omar" in table, "Ida found:", "Ida" in table)
print("pairs:", len(table))
try:
    table.remove("Omar")
except KeyError as error:
    print("Not here:", error)
