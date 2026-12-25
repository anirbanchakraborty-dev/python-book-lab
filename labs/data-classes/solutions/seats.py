from dataclasses import dataclass


@dataclass(frozen=True)
class Seat:
    """A seat in a theater."""

    row: str
    number: int

    @property
    def label(self) -> str:
        """The text on the ticket, such as C12."""
        return f"{self.row}{self.number}"


sold: set[Seat] = set()
for seat in [Seat("C", 12), Seat("C", 13), Seat("C", 12)]:
    if seat in sold:
        print(seat.label, "is taken")
    else:
        sold.add(seat)
        print(seat.label, "is sold")
print(len(sold))
