class ShoppingList:
    """Things that one person has to buy."""

    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add(self, item):
        """Put one more thing on the list."""
        self.items.append(item)


anna = ShoppingList("Anna")
omar = ShoppingList("Omar")
anna.add("bread")
omar.add("nails")
print(anna.owner, anna.items)
print(omar.owner, omar.items)
print(anna.items is omar.items)
print(vars(anna))
