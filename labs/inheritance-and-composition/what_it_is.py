class Ticket:
    """A ticket that is paid for at each trip."""


class SeasonTicket(Ticket):
    """A ticket with one price for all trips of a month."""


season = SeasonTicket()
print(isinstance(season, SeasonTicket))
print(isinstance(season, Ticket))
print(isinstance(Ticket(), SeasonTicket))
print(type(season) is Ticket)
print([each.__name__ for each in SeasonTicket.mro()])
print(isinstance(True, int))
