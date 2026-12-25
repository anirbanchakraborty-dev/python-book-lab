"""Gives boxes back, and shows why an array should not shrink too early."""


class Shelf:
    """Counts the boxes and copies of an array that grows and shrinks."""

    def __init__(self, shrink_below):
        self.shrink_below = shrink_below  # the used part that is too little
        self.room = 1
        self.used = 0
        self.copied = 0

    def add(self):
        """Add one item at the end."""
        if self.used == self.room:
            self.copied = self.copied + self.used
            self.room = 2 * self.room
        self.used = self.used + 1

    def take(self):
        """Take the last item away."""
        self.used = self.used - 1
        if self.room > 1 and self.used <= self.room * self.shrink_below:
            self.copied = self.copied + self.used
            self.room = self.room // 2


shelf = Shelf(1 / 4)
for item in range(20):
    shelf.add()
print("used", shelf.used, "of", shelf.room)
while shelf.used:
    room = shelf.room
    shelf.take()
    if shelf.room != room:
        print("used", shelf.used, "of", shelf.room)

print()
for part in [1 / 2, 1 / 4]:
    shelf = Shelf(part)
    for item in range(64):
        shelf.add()
    before = shelf.copied
    for turn in range(100):
        shelf.add()
        shelf.take()
    print(f"shrink at {part}: {shelf.copied - before:,} copied in 100 turns")
