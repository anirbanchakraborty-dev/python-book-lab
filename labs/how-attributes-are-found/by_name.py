"""Finds attributes whose names are kept in text."""


class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds


song = Song("Blue Sky", 200)
for name in ["title", "seconds", "composer"]:
    print(f"{name}: {getattr(song, name, 'not known')}")

print(hasattr(song, "title"), hasattr(song, "composer"))
setattr(song, "composer", "Maya")
print(song.composer)
