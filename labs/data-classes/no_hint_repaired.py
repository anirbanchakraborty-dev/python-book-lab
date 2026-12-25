from dataclasses import dataclass, fields


@dataclass
class Song:
    """A song with three fields."""

    title: str
    seconds: int
    stars: int = 0


rain = Song("Rain", 185)
rain.stars = 5
print(rain)
print(rain == Song("Rain", 185))
print([field.name for field in fields(Song)])
