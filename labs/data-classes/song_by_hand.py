class Song:
    """A song with its title and its length in seconds."""

    def __init__(self, title: str, seconds: int) -> None:
        self.title = title
        self.seconds = seconds

    def __repr__(self) -> str:
        return f"Song(title={self.title!r}, seconds={self.seconds!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Song):
            return NotImplemented
        return (self.title, self.seconds) == (other.title, other.seconds)


rain = Song("Rain", 185)
print(rain)
print(rain == Song("Rain", 185))
