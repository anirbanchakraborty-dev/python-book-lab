"""Keeps answers only as long as something else still uses them."""

from weakref import WeakValueDictionary


class Picture:
    def __init__(self, name):
        print(f"  reading {name} from the disk")
        self.name = name


shelf = WeakValueDictionary()


def picture(name):
    """Return the picture on the shelf, or read it and put it there."""
    found = shelf.get(name)
    if found is None:
        found = Picture(name)
        shelf[name] = found
    return found


first = picture("beach")
second = picture("beach")
print("the same picture:", first is second, "- on the shelf:", len(shelf))
del first
print("one name left - on the shelf:", len(shelf))
del second
print("no name left - on the shelf:", len(shelf))
third = picture("beach")
