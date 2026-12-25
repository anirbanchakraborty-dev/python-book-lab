"""Gives a class an equality and no hash, so that it cannot be a key."""


class Tag:
    """A word for which capitals do not matter."""

    def __init__(self, word):
        self.word = word

    def __eq__(self, other):
        return self.word.lower() == other.word.lower()


photos = {Tag("Beach"): 12}
