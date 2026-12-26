"""Prints the day from which a computer counts its seconds."""

from datetime import datetime

start = datetime.utcfromtimestamp(0)
print("day:", start.date())
