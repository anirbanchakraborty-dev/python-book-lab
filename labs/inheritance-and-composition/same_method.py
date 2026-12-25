class Ticket:
    """A ticket that is paid for at each trip."""

    def __init__(self, fare):
        self.fare = fare

    def cost(self, trips):
        """Return what a number of trips costs."""
        return self.fare * trips


class SeasonTicket(Ticket):
    """A ticket with one price for all trips of a month."""

    def cost(self, trips):
        """Return the price of the month."""
        return self.fare


class Bicycle:
    """A bicycle, which needs a repair after every 20 trips."""

    def cost(self, trips):
        """Return what the repairs cost."""
        return trips // 20 * 15


def cheapest(ways, trips):
    """Return the way of travelling that costs the least."""
    return min(ways, key=lambda way: way.cost(trips))


ways = [Ticket(3), SeasonTicket(60), Bicycle()]
for way in ways:
    print(type(way).__name__, way.cost(30))
print("Cheapest:", type(cheapest(ways, 30)).__name__)
print("Cheapest:", type(cheapest(ways[:2], 5)).__name__)
