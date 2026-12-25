"""Builds a queue from two stacks, and counts how often an item is moved."""


class Queue:
    """New items go on one stack. Old ones are taken from the other."""

    def __init__(self):
        self.new = []
        self.old = []
        self.moved = 0

    def join(self, item):
        """Put an item on the stack of new ones."""
        self.new.append(item)

    def leave(self):
        """Take the oldest item. Turn the new stack over when it is needed."""
        if not self.old:
            while self.new:
                self.old.append(self.new.pop())
                self.moved = self.moved + 1
        if not self.old:
            raise IndexError("the queue is empty")
        return self.old.pop()


line = Queue()
for name in ["Anna", "Omar", "Leo"]:
    line.join(name)
print("new", line.new, "old", line.old)
print(line.leave(), "leaves, new", line.new, "old", line.old)
line.join("Maya")
print("Maya joins, new", line.new, "old", line.old)
for turn in range(3):
    print(line.leave(), "leaves, new", line.new, "old", line.old)
print("moved", line.moved, "times for 4 people")
