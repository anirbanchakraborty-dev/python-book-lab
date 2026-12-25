"""Links three songs by hand, and adds a fourth between two of them."""


class Song:
    """A title, and an arrow to the song that is played next."""

    def __init__(self, title):
        self.title = title
        self.next = None


def show(first):
    """Print the songs in the order in which they are played."""
    line = ""
    song = first
    while song is not None:
        line = line + song.title + " -> "
        song = song.next
    print(line + "end")


rain = Song("Rain")
lamp = Song("Lamp")
home = Song("Home")
rain.next = lamp
lamp.next = home
show(rain)

coast = Song("Coast")
coast.next = rain.next  # first save where the arrow of Rain points
rain.next = coast  # then move the arrow
show(rain)
