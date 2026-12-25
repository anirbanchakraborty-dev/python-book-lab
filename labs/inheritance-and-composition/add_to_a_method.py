class Ticket:
    """A ticket that is paid for at each trip."""

    def __init__(self, line, fare):
        self.line = line
        self.fare = fare

    def lines(self):
        """Return the lines that are printed on the ticket."""
        return [self.line, f"Fare {self.fare}"]


class NightTicket(Ticket):
    """A ticket for the night bus, with a note added."""

    def lines(self):
        """Return the usual lines and one more."""
        return super().lines() + ["Valid from 23:00 to 05:00"]


print(Ticket("Bus 4", 3).lines())
print(NightTicket("Bus N1", 5).lines())
