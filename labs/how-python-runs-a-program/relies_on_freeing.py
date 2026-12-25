"""Relies on a file being closed at the moment its object is freed."""

import gc
from pathlib import Path


class Page:
    def __init__(self, diary):
        self.diary = diary


class Diary:
    """Open a file, and never close it."""

    def __init__(self, path, with_page):
        self.file = open(path, "w", encoding="utf-8")
        if with_page:
            self.page = Page(self)  # the page and the diary now form a cycle


def write(path, with_page):
    diary = Diary(path, with_page)
    diary.file.write("Dear diary")


def length(path):
    return len(Path(path).read_text(encoding="utf-8"))


write("plain.txt", with_page=False)
print("without a cycle:", length("plain.txt"), "characters in the file")
write("cycle.txt", with_page=True)
print("with a cycle:", length("cycle.txt"), "characters in the file")
gc.collect()
print("after gc.collect():", length("cycle.txt"), "characters in the file")
