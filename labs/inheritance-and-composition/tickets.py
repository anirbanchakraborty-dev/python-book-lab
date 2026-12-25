class Ticket:
    """A ticket that is paid for at each trip."""

    def __init__(self, line, fare):
        self.line = line
        self.fare = fare

    def cost(self, trips):
        """Return what a number of trips costs."""
        return self.fare * trips

    def describe(self, trips):
        """Return one line about the cost."""
        return f"{self.line}: {trips} trips cost {self.cost(trips)}"


class SeasonTicket(Ticket):
    """A ticket with one price for all trips of a month."""

    def __init__(self, line, fare, monthly):
        super().__init__(line, fare)
        self.monthly = monthly

    def cost(self, trips):
        """Return the monthly price, whatever the number of trips."""
        return self.monthly


single = Ticket("Bus 4", 3)
season = SeasonTicket("Bus 4", 3, 60)
for trips in [10, 30]:
    print(single.describe(trips))
    print(season.describe(trips))
print(vars(season))
