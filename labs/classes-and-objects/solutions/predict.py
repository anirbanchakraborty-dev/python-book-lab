class Lamp:
    """A lamp that is on or off."""

    room = "hall"

    def __init__(self):
        self.on = False

    def press(self):
        """Switch the lamp on or off."""
        self.on = not self.on


first = Lamp()
second = Lamp()
third = first
first.press()
third.press()
second.press()
second.room = "kitchen"
Lamp.room = "cellar"
print(first.on, second.on, third.on)
print(first.room, second.room, third.room)
