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


# A set keeps each word once. The rule settles the order of equal lengths.
different = set(words_of(PASSAGE))
ranked = sorted(different, key=lambda word: (-len(word), word))
for word in ranked[:5]:
    print(len(word), word)
