class Song:
    """A song with its title and its length in seconds."""

    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

    def __repr__(self):
        return f"Song({self.title!r}, {self.seconds!r})"

    def __eq__(self, other):
        if not isinstance(other, Song):
            return NotImplemented
        return (self.title, self.seconds) == (other.title, other.seconds)


rain = Song("Rain", 185)
print(rain)
print(rain == Song("Rain", 185))
print(rain in [Song("Early Bus", 240), Song("Rain", 185)])
