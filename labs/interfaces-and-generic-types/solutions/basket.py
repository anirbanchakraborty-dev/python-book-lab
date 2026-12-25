from dataclasses import dataclass
from typing import Protocol


class Priced(Protocol):
    """Anything that can say what it costs."""

    def cost(self) -> int: ...


@dataclass
class Book:
    """A book with one price."""

    title: str
    price: int

    def cost(self) -> int:
        """Return the price."""
        return self.price


@dataclass
class Apples:
    """Apples, sold by weight."""

    kilos: int
    price_per_kilo: int

    def cost(self) -> int:
        """Return the price of the whole weight."""
        return self.kilos * self.price_per_kilo


def total(things: list[Priced]) -> int:
    """Return what everything costs."""
    return sum(thing.cost() for thing in things)


print(total([Book("The Harbor", 14), Apples(3, 2)]))
