"""A number that counts how often it is compared and how often it is hashed."""


class Counted:
    """A number whose class keeps the two counts for all its objects."""

    compared = 0
    hashed = 0

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        Counted.compared = Counted.compared + 1
        return self.value == other.value

    def __lt__(self, other):
        Counted.compared = Counted.compared + 1
        return self.value < other.value

    def __hash__(self):
        Counted.hashed = Counted.hashed + 1
        return hash(self.value)


def start_again():
    """Set both counts back to zero."""
    Counted.compared = 0
    Counted.hashed = 0
