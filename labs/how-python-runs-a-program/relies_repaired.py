"""Closes the file with a with line, whatever refers to the diary."""

from pathlib import Path


class Page:
    def __init__(self, diary):
        self.diary = diary


class Diary:
    def __init__(self, path):
        self.path = path
        self.page = Page(self)

    def __enter__(self):
        self.file = open(self.path, "w", encoding="utf-8")
        return self

    def __exit__(self, kind, error, trace):
        self.file.close()


with Diary("cycle.txt") as diary:
    diary.file.write("Dear diary")
text = Path("cycle.txt").read_text(encoding="utf-8")
print("with a cycle:", len(text), "characters in the file")
