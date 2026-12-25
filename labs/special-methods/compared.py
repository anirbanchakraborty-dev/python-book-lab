class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours + minutes // 60
        self.minutes = minutes % 60

    def __repr__(self):
        return f"Duration({self.hours}, {self.minutes})"

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return (self.hours, self.minutes) == (other.hours, other.minutes)

    def __lt__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return (self.hours, self.minutes) < (other.hours, other.minutes)


film = Duration(1, 45)
bus = Duration(0, 30)
print(film == Duration(0, 105))
print(film != bus)
print(film == "1 h 45 min")
print(bus < film)
print(bus > film)
print(sorted([film, bus, Duration(1, 5)]))
print(max(film, bus))
