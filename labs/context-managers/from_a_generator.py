"""Writes the same manager as a generator with one yield."""

from contextlib import contextmanager

settings = {"language": "English"}


@contextmanager
def changed(name, value):
    before = settings[name]
    settings[name] = value
    print(f"  up to yield: {name} is now {value}")
    try:
        yield before
    finally:
        settings[name] = before
        print(f"  after yield: {name} is {before} again")


with changed("language", "Norwegian") as before:
    print("  inside:", settings["language"], "in place of", before)
print("after:", settings["language"])

try:
    with changed("language", "Hindi"):
        raise ValueError("a wrong word")
except ValueError as error:
    print("caught outside:", error)
print("after:", settings["language"])
