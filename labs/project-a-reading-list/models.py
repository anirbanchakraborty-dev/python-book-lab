"""The books of a reading list."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class NewBook:
    """A book that has been checked and is not in the list yet."""

    title: str
    author: str


@dataclass(frozen=True)
class Book:
    """A book in the list. It has a day once it has been read."""

    number: int
    title: str
    author: str
    read_on: date | None = None

    def __str__(self) -> str:
        state = f"read on {self.read_on}" if self.read_on else "to read"
        return f"{self.number}. {self.title}, {self.author} ({state})"
