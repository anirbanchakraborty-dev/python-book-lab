from dataclasses import dataclass, field


@dataclass
class Playlist:
    """Songs in the order in which they are played."""

    name: str
    songs: list[str] = field(default_factory=list)


morning = Playlist("Morning")
evening = Playlist("Evening")
morning.songs.append("Rain")
print(morning)
print(evening)
