PASSAGE = """The ferry left the island at six, as it did every morning.
On the deck stood Mara with a box of bread for the market. The sea was calm,
and the light was slow to come. "Is the market open today?" asked a boy.
"The market is always open," said Mara, "but the bread is gone by nine."
The boy counted his coins. He had enough for one small loaf. When the ferry
reached the harbor, the boy carried the box to the market. The bread was gone
by eight. Mara gave the boy the last loaf, and the boy gave Mara his coins.
The ferry went back to the island at noon, with an empty box, a calm sea and
no bread."""
MARKS = ".,?!:;\"'()"
COMMON = {
    "a", "an", "and", "as", "at", "but", "by", "did", "for", "had", "he",
    "his", "is", "it", "no", "of", "on", "the", "to", "was", "when", "with",
}  # fmt: skip


def clean(piece):
    """Return a piece of text in small letters, without marks at its ends."""
    return piece.strip(MARKS).lower()


def words_of(text):
    """Return the words of a text in order, leaving out empty pieces."""
    words = [clean(piece) for piece in text.split()]
    return [word for word in words if word != ""]


def count_words(words):
    """Return how often each word occurs, leaving out the common words."""
    counts = {}
    for word in words:
        if word not in COMMON:
            counts[word] = counts.get(word, 0) + 1
    return counts


def most_frequent(counts, how_many):
    """Return the most frequent words, with equal counts in spelling order."""
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return ranked[:how_many]


def main():
    """Print the ten most frequent words of the passage."""
    words = words_of(PASSAGE)
    counts = count_words(words)
    print(f"{len(words)} words, {len(counts)} different ones counted")
    for word, count in most_frequent(counts, 10):
        print(f"{word:<8}{count:>3}")


assert count_words(["sea", "the", "sea"]) == {"sea": 2}
assert most_frequent({"b": 1, "a": 1, "c": 4}, 2) == [("c", 4), ("a", 1)]
assert most_frequent({}, 10) == []
main()
