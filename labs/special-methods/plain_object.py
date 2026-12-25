class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes


film = Duration(1, 45)
print(film)
print(film == Duration(1, 45))
