"""Prints the day from which a computer counts its seconds."""

from datetime import UTC, datetime

start = datetime.fromtimestamp(0, tz=UTC)
print("day:", start.date())
