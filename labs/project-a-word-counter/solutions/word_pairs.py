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


def words_of(text):
    """Return the words of a text in order, leaving out empty pieces."""
    words = [piece.strip(MARKS).lower() for piece in text.split()]
    return [word for word in words if word != ""]


def count_pairs(words):
    """Return how often each word is followed by each other word."""
    counts = {}
    for pair in zip(words, words[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts


assert count_pairs(["a", "b", "a", "b"]) == {("a", "b"): 2, ("b", "a"): 1}
counts = count_pairs(words_of(PASSAGE))
ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
for (first, second), count in ranked[:6]:
    print(count, first, second)
