from dataclasses import dataclass


@dataclass
class Rectangle:
    """A rectangle in centimeters."""

    width: int
    height: int

    @property
    def area(self) -> int:
        """The area, worked out each time it is asked for."""
        return self.width * self.height


card = Rectangle(8, 5)
print(card.area)
card.width = 10
print(card.area)
print(card)
