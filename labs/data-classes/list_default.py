from dataclasses import dataclass

try:

    @dataclass
    class Playlist:
        """Songs in the order in which they are played."""

        name: str
        songs: list[str] = []

except ValueError as error:
    print("ValueError:", error)
