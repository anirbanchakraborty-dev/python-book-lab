class Playlist:
    """Songs in the order in which they are played."""

    def __init__(self, name):
        self.name = name
        self._titles = []

    def add(self, title):
        """Put a song at the end."""
        self._titles.append(title)

    def __len__(self):
        return len(self._titles)

    def __contains__(self, title):
        return title in self._titles

    def __str__(self):
        return f"{self.name}: {', '.join(self._titles) or 'no songs'}"


morning = Playlist("Morning")
print(morning, len(morning))
morning.add("Early Bus")
morning.add("Open Window")
print(morning, len(morning))
print("Early Bus" in morning, "Rain" in morning)
