class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return (self.hours, self.minutes) == (other.hours, other.minutes)


film = Duration(1, 45)
print(film == Duration(1, 45))
print({film, Duration(0, 30)})
