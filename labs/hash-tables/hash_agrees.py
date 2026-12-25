"""Takes the hash from the same text that decides whether tags are equal."""


class Tag:
    """A word for which capitals do not matter."""

    def __init__(self, word):
        self.word = word

    def __eq__(self, other):
        return self.word.lower() == other.word.lower()

    def __hash__(self):
        return hash(self.word.lower())


photos = {Tag("Beach"): 12}
print("equal:", Tag("Beach") == Tag("beach"))
print("same hash:", hash(Tag("Beach")) == hash(Tag("beach")))
print("found in the dictionary:", Tag("beach") in photos)
photos[Tag("beach")] = 3
print("entries for one tag:", len(photos), "with", photos[Tag("BEACH")], "photos")
