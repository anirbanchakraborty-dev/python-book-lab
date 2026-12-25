"""The things a library keeps: members, loans and books."""

from dataclasses import dataclass
from datetime import date
from enum import Enum


class Status(Enum):
    """The state of a book."""

    AVAILABLE = "available"
    LENT = "lent"
    LOST = "lost"


@dataclass(frozen=True)
class Member:
    """A person who may borrow books."""

    code: str
    name: str


@dataclass(frozen=True)
class Loan:
    """Who has a book, and the last day on which it may come back."""

    member: Member
    due: date


@dataclass
class Book:
    """One book of the library, with its loan while it has one."""

    code: str
    title: str
    author: str
    status: Status = Status.AVAILABLE
    loan: Loan | None = None
