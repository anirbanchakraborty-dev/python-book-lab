class Backpack(list):
    """A backpack that should hold three things at most."""

    def add(self, thing):
        """Put one thing in, if there is room."""
        if len(self) == 3:
            raise ValueError("the backpack is full")
        self.append(thing)


bag = Backpack()
bag.add("rope")
bag.add("lamp")
bag.add("map")
bag.append("tent")
bag.insert(0, "stove")
print(len(bag), bag)
