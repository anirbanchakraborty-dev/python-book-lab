"""Counts how often a way of sorting compares two items."""


class Counted:
    """A value that counts each comparison made with <."""

    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.comparisons += 1
        return self.value < other.value


def count(method, values):
    """Sort the values with a method and return the comparisons it made."""
    Counted.comparisons = 0
    result = method([Counted(value) for value in values])
    assert [item.value for item in result] == sorted(values)
    return Counted.comparisons
