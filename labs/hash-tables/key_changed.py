"""Changes a key after it was stored, and can no longer find it."""


class Seat:
    """A row and a number. Both can be changed, which a key must not allow."""

    def __init__(self, row, number):
        self.row = row
        self.number = number

    def __eq__(self, other):
        return (self.row, self.number) == (other.row, other.number)

    def __hash__(self):
        return self.row * 100 + self.number

    def __repr__(self):
        return f"Seat({self.row}, {self.number})"


seat = Seat(1, 2)
taken = {seat: "Anna"}
print(taken, "hash", hash(seat), "found:", seat in taken)
seat.number = 5
print(taken, "hash", hash(seat), "found:", seat in taken)
print("Seat(1, 2) found:", Seat(1, 2) in taken)
print("in the list of keys:", seat in list(taken))
