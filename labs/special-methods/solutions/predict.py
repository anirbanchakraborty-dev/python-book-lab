class Box:
    """A box with a number of apples."""

    def __init__(self, apples):
        self.apples = apples

    def __str__(self):
        return f"{self.apples} apples"

    def __repr__(self):
        return f"Box({self.apples})"

    def __len__(self):
        return self.apples


small, empty = Box(3), Box(0)
print(small)
print([small, empty])
print(len(small) + len(empty))
print("full" if empty else "empty")
print(small == Box(3))
