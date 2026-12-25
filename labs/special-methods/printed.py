class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        return f"{self.hours} h {self.minutes} min"


film = Duration(1, 45)
print(film)
print(f"The film takes {film}.")
print(str(film))
print(len(str(film)))
