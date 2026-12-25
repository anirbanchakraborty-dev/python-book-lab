from __future__ import annotations


class Duration:
    """A length of time in minutes."""

    def __init__(self, minutes: int) -> None:
        self.minutes = minutes

    def __add__(self, other: Duration) -> Duration:
        return Duration(self.minutes + other.minutes)


print((Duration(45) + Duration(30)).minutes)
