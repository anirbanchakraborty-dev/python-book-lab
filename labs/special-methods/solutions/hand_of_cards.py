SUITS = ["clubs", "diamonds", "hearts", "spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


class Card:
    """A playing card, such as the 10 of hearts."""

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def _place(self):
        """Return the numbers that a card is sorted by."""
        return (SUITS.index(self.suit), RANKS.index(self.rank))

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def __eq__(self, other):
        if not isinstance(other, Card):
            return NotImplemented
        return self._place() == other._place()

    def __lt__(self, other):
        if not isinstance(other, Card):
            return NotImplemented
        return self._place() < other._place()

    def __hash__(self):
        return hash(self._place())


hand = [
    Card("K", "hearts"),
    Card("2", "spades"),
    Card("10", "hearts"),
    Card("9", "hearts"),
    Card("A", "clubs"),
]
for card in sorted(hand):
    print(card)
