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


def words_of(text):
    """Return the words of a text in order, leaving out empty pieces."""
    words = [piece.strip(MARKS).lower() for piece in text.split()]
    return [word for word in words if word != ""]


def count_words(words):
    """Return how often each word occurs, leaving out the common words."""
    counts = {}
    for word in words:
        if word not in COMMON:
            counts[word] = counts.get(word, 0) + 1
    return counts


def bar_line(word, count):
    """Return a word, a star for each time it occurs, and the count."""
    return f"{word:<8}{'*' * count} {count}"


assert bar_line("sea", 2) == "sea     ** 2"
counts = count_words(words_of(PASSAGE))
ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
for word, count in ranked[:10]:
    print(bar_line(word, count))
