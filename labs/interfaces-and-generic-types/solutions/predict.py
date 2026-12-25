from abc import ABC, abstractmethod


class Animal(ABC):
    """An animal that says something."""

    def speak(self) -> str:
        """Return a sentence."""
        return f"I say {self.sound()}."

    @abstractmethod
    def sound(self) -> str:
        """Return the sound."""


class Cat(Animal):
    """A cat."""

    def sound(self) -> str:
        return "meow"


class Fish(Animal):
    """A fish, for which no sound was written."""


for kind in [Cat, Fish, Animal]:
    try:
        print(kind.__name__, kind().speak())
    except TypeError:
        print(kind.__name__, "cannot be made")
