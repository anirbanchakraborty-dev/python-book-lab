class Playlist:
    """Songs in the order in which they are played."""

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title, seconds):
        """Put a song at the end."""
        self.songs.append((title, seconds))

    def remove(self, title):
        """Take out every song with a title, and return how many there were."""
        before = len(self.songs)
        self.songs = [song for song in self.songs if song[0] != title]
        return before - len(self.songs)

    def length(self):
        """Return the time of all songs as text, such as 7:05."""
        minutes, seconds = divmod(sum(song[1] for song in self.songs), 60)
        return f"{minutes}:{seconds:02}"


morning = Playlist("Morning")
evening = Playlist("Evening")
morning.add("Early Bus", 185)
morning.add("Open Window", 240)
evening.add("Last Light", 200)
print(morning.name, morning.length())
print(evening.name, evening.length())

print(morning.remove("Early Bus"), "song taken out")
print(morning.remove("Rain"), "songs taken out")
print(morning.name, morning.length())
