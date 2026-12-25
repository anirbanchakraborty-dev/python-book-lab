from dataclasses import dataclass


@dataclass
class Song:
    """A song with its title, its length and what a listener thinks of it."""

    title: str
    seconds: int = 180
    stars: int | None = None


print(Song("Rain"))
print(Song("Early Bus", 240))
print(Song("Last Light", stars=5))
