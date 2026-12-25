from dataclasses import dataclass


@dataclass
class Song:
    """A song with its title and its length in seconds."""

    title: str
    seconds: int


rain = Song("Rain", "185")
print(rain)
print(rain.seconds * 2)
