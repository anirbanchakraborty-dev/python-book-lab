"""Reads a birthday that has no year."""

from datetime import datetime

try:
    birthday = datetime.strptime("25 12", "%d %m")
    print("day:", birthday.day, "month:", birthday.month)
except ValueError as error:
    print("ValueError:", error)
