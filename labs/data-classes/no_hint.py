from dataclasses import dataclass, fields


@dataclass
class Song:
    """A song, with one line that is not a field."""

    title: str
    seconds: int
    stars = 0


rain = Song("Rain", 185)
rain.stars = 5
print(rain)
print(rain.stars, Song.stars)
print(rain == Song("Rain", 185))
print([field.name for field in fields(Song)])
