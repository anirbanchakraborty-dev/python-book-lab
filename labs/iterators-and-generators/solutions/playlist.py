"""Two classes that a for loop accepts."""


class Playlist:
    """Songs in order. Each loop gets a new iterator from __iter__."""

    def __init__(self, songs):
        self.songs = songs

    def __iter__(self):
        for song in self.songs:
            yield song.title()


class Countdown:
    """An iterator of its own, which can be used only once."""

    def __init__(self, start):
        self.left = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.left == 0:
            raise StopIteration
        self.left -= 1
        return self.left + 1


songs = Playlist(["blue sky", "long road"])
for song in songs:
    print(song)
print("again:", list(songs))

countdown = Countdown(3)
print(list(countdown))
print("again:", list(countdown))
