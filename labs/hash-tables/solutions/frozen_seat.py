"""Makes a key that cannot change, with a frozen data class."""

from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Seat:
    """A row and a number, compared and hashed together."""

    row: int
    number: int


seat = Seat(1, 2)
taken = {seat: "Anna"}
try:
    seat.number = 5
except FrozenInstanceError as error:
    print("Refused:", error)
print(taken[Seat(1, 2)], "sits on", seat)
print("same hash:", hash(Seat(1, 2)) == hash(seat))
