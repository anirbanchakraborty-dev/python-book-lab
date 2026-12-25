"""Leaves finally out, so an error keeps the setting changed."""

from contextlib import contextmanager

settings = {"language": "English"}


@contextmanager
def changed(name, value):
    before = settings[name]
    settings[name] = value
    yield
    settings[name] = before


with changed("language", "Norwegian"):
    pass
print("after a good block:", settings["language"])

try:
    with changed("language", "Hindi"):
        raise ValueError("a wrong word")
except ValueError as error:
    print("caught outside:", error)
print("after an error:", settings["language"])
