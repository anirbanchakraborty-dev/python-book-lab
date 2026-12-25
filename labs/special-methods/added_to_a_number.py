class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours + minutes // 60
        self.minutes = minutes % 60

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(self.hours + other.hours, self.minutes + other.minutes)


film = Duration(1, 45)
print(isinstance(film, Duration), isinstance(5, Duration))
print(film + 5)
