from dataclasses import dataclass


@dataclass
class Song:
    """A song, with one line that is not a field."""

    title: str
    seconds: int
    stars = 0


print(Song("Rain", 185, stars=5))
