class Duration:
    """A length of time in hours and minutes."""

    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        return f"{self.hours} h {self.minutes} min"

    def __repr__(self):
        return f"Duration({self.hours}, {self.minutes})"


film = Duration(1, 45)
print(film)
print(repr(film))
print([film, Duration(0, 30)])

title = "Rain"
print(title, repr(title))
print(f"{title} {title!r}")
print(f"{film} {film!r}")
