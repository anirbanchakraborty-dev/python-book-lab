import json
from dataclasses import asdict, dataclass


@dataclass
class Song:
    """A song with its title and its length in seconds."""

    title: str
    seconds: int


songs = [Song("Rain", 185), Song("Early Bus", 240)]
text = json.dumps([asdict(song) for song in songs])
print(text)

loaded = [Song(item["title"], item["seconds"]) for item in json.loads(text)]
print(loaded)
print(loaded == songs)
print(loaded is songs)
