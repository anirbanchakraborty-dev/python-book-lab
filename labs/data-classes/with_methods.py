from dataclasses import dataclass, field


@dataclass
class Song:
    """A song with its title and its length in seconds."""

    title: str
    seconds: int

    def __str__(self) -> str:
        return f"{self.title} ({self.seconds // 60}:{self.seconds % 60:02})"


@dataclass
class Playlist:
    """Songs in the order in which they are played."""

    name: str
    songs: list[Song] = field(default_factory=list)

    def longest(self) -> Song:
        """Return the song that takes the most time."""
        return max(self.songs, key=lambda song: song.seconds)


morning = Playlist("Morning", [Song("Rain", 185), Song("Early Bus", 240)])
print(morning.longest())
print(morning)
