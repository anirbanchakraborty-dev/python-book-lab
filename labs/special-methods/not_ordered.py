class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __lt__(self, other):
        return (self.hours, self.minutes) < (other.hours, other.minutes)


film = Duration(1, 45)
bus = Duration(0, 30)
print(bus < film)
print(bus <= film)
