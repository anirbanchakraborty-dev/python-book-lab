"""A folder and its files, without a cycle that needs the collector."""

import gc
import weakref


class Folder:
    def __init__(self, name):
        self.name = name
        self.files = []

    def __del__(self):
        print(f"    {self.name} is freed")


class File:
    """A file finds its folder through a weak reference."""

    def __init__(self, name, folder):
        self.name = name
        self.folder = weakref.ref(folder)
        folder.files.append(self)


gc.disable()  # to show that the collector is not needed
photos = Folder("photos")
beach = File("beach.jpg", photos)
print(beach.name, "is in", beach.folder().name)
print("del photos")
del photos
print(beach.name, "is in", beach.folder())
