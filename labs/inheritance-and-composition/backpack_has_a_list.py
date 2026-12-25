class Backpack:
    """A backpack that holds three things at most."""

    def __init__(self):
        self._things = []

    def add(self, thing):
        """Put one thing in, if there is room."""
        if len(self._things) == 3:
            raise ValueError("the backpack is full")
        self._things.append(thing)

    def __len__(self):
        return len(self._things)


bag = Backpack()
for thing in ["rope", "lamp", "map", "tent"]:
    try:
        bag.add(thing)
    except ValueError as error:
        print(f"No room for the {thing}: {error}")
print(len(bag))

try:
    bag.append("tent")
except AttributeError as error:
    print(error)
