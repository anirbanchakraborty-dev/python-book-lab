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


def clean(piece):
    """Return a piece of text in small letters, without marks at its ends."""
    return piece.strip(MARKS).lower()


def words_of(text):
    """Return the words of a text in order, leaving out empty pieces."""
    words = [clean(piece) for piece in text.split()]
    return [word for word in words if word != ""]


def count_words(words):
    """Return a dictionary from each word to how often it occurs."""
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


counts = count_words(words_of(PASSAGE))
print(len(counts), "different words")
print(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:5])
