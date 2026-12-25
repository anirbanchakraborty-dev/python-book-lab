PASSAGE = """The ferry left the island at six, as it did every morning.
On the deck stood Mara with a box of bread for the market. The sea was calm,
and the light was slow to come. "Is the market open today?" asked a boy.
"The market is always open," said Mara, "but the bread is gone by nine."
The boy counted his coins. He had enough for one small loaf. When the ferry
reached the harbor, the boy carried the box to the market. The bread was gone
by eight. Mara gave the boy the last loaf, and the boy gave Mara his coins.
The ferry went back to the island at noon, with an empty box, a calm sea and
no bread."""

pieces = PASSAGE.split()
print(len(pieces), "pieces")
print(pieces[:12])
print([piece for piece in pieces if "market" in piece])
