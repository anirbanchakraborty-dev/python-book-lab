import json
from dataclasses import asdict, dataclass, field


@dataclass
class Song:
    """A song with its title and its length in seconds."""

    title: str
    seconds: int


@dataclass
class Playlist:
    """Songs in the order in which they are played."""

    name: str
    songs: list[Song] = field(default_factory=list)


morning = Playlist("Morning", [Song("Rain", 185), Song("Early Bus", 240)])
print(asdict(morning))
print(json.dumps(asdict(morning), indent=2))
