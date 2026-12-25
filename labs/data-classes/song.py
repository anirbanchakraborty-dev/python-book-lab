from dataclasses import dataclass


@dataclass
class Song:
    """A song with its title and its length in seconds."""

    title: str
    seconds: int


rain = Song("Rain", 185)
print(rain)
print(rain == Song("Rain", 185))
print(rain == Song("Rain", 190))

rain.seconds = 190
print(rain.title, rain.seconds)
print(Song(seconds=240, title="Early Bus"))
