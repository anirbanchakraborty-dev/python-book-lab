class Bird:
    """A bird."""

    def name(self):
        """Return the name of the kind of bird."""
        return "bird"

    def speak(self):
        """Return what the bird says."""
        return f"The {self.name()} sings."


class Crow(Bird):
    """A crow."""

    def name(self):
        """Return the name of the kind of bird."""
        return "crow"


class Penguin(Bird):
    """A penguin."""

    def name(self):
        """Return the name of the kind of bird."""
        return "small " + super().name()

    def speak(self):
        """Return what the penguin says."""
        return super().speak() + " It also swims."


for bird in [Bird(), Crow(), Penguin()]:
    print(bird.speak())
print(isinstance(Crow(), Penguin))
