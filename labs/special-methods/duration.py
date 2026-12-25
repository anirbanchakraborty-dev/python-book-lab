class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours + minutes // 60
        self.minutes = minutes % 60

    def _parts(self):
        """Return what two durations are compared by."""
        return (self.hours, self.minutes)

    def __str__(self):
        return f"{self.hours} h {self.minutes} min"

    def __repr__(self):
        return f"Duration({self.hours}, {self.minutes})"

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(self.hours + other.hours, self.minutes + other.minutes)

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self._parts() == other._parts()

    def __lt__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self._parts() < other._parts()

    def __hash__(self):
        return hash(self._parts())


trip = [Duration(0, 25), Duration(2, 50), Duration(0, 10)]
for part in sorted(trip):
    print(part)
print("In all:", sum(trip, Duration(0, 0)))
print("Longest:", max(trip))
print(trip)
