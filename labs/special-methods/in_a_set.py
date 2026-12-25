class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __repr__(self):
        return f"Duration({self.hours}, {self.minutes})"

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return (self.hours, self.minutes) == (other.hours, other.minutes)

    def __hash__(self):
        return hash((self.hours, self.minutes))


film = Duration(1, 45)
print(hash(film) == hash(Duration(1, 45)))
print(len({film, Duration(1, 45), Duration(0, 30)}))

names = {Duration(1, 45): "film", Duration(0, 30): "bus"}
print(names[film])
