class Ticket:
    """A ticket that is paid for at each trip."""

    def __init__(self, line, fare):
        self.line = line
        self.fare = fare

    def describe(self):
        """Return one line about the ticket."""
        return f"{self.line}, fare {self.fare}"


class SeasonTicket(Ticket):
    """A ticket with one price for all trips of a month."""

    def __init__(self, line, fare, monthly):
        self.monthly = monthly


season = SeasonTicket("Bus 4", 3, 60)
print(vars(season))
print(season.describe())
