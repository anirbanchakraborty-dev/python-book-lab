"""Measures the memory of 100,000 objects with and without __slots__."""

import tracemalloc

COUNT = 100_000


class WithDictionary:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class WithSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def bytes_each(cls):
    """Return the memory used for each object, the list's box included."""
    tracemalloc.start()
    points = [cls(1, 2) for _ in range(COUNT)]
    used, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return round(used / len(points))


plain = bytes_each(WithDictionary)
slots = bytes_each(WithSlots)
print(f"without __slots__: {plain} bytes for each object")
print(f"with __slots__:    {slots} bytes for each object")
print(f"saved: {1 - slots / plain:.0%}")
