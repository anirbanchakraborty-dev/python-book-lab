class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        print(f"{self.hours} h {self.minutes} min")


film = Duration(1, 45)
print(film)
