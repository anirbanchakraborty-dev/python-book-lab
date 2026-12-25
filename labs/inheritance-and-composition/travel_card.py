class Ticket:
    """A ticket that is paid for at each trip."""

    def __init__(self, fare):
        self.fare = fare

    def cost(self, trips):
        """Return what a number of trips costs."""
        return self.fare * trips


class SeasonTicket:
    """A ticket with one price for all trips of a month."""

    def __init__(self, monthly):
        self.monthly = monthly

    def cost(self, trips):
        """Return the price of the month."""
        return self.monthly


class TravelCard:
    """A card with a name on it, which holds one ticket."""

    def __init__(self, name, ticket):
        self.name = name
        self.ticket = ticket
        self.trips = 0

    def ride(self, trips):
        """Count a number of trips."""
        self.trips += trips

    def cost(self):
        """Ask the ticket what the trips cost."""
        return self.ticket.cost(self.trips)


card = TravelCard("Anna", Ticket(3))
card.ride(30)
print(card.name, card.cost())

card.ticket = SeasonTicket(60)
print(card.name, card.cost())
