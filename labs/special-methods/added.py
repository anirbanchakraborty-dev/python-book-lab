class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours + minutes // 60
        self.minutes = minutes % 60

    def __repr__(self):
        return f"Duration({self.hours}, {self.minutes})"

    def __add__(self, other):
        return Duration(self.hours + other.hours, self.minutes + other.minutes)


film = Duration(1, 45)
bus = Duration(0, 30)
print(film + bus)
print(film.__add__(bus))
print(film, bus)
print(sum([film, bus, bus], Duration(0, 0)))
