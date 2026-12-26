"""Reads a birthday that has no year, by giving it one."""

from datetime import datetime

LEAP_YEAR = 2000  # so that 29 February can be read too

for text in ["25 12", "29 02"]:
    birthday = datetime.strptime(f"{text} {LEAP_YEAR}", "%d %m %Y")
    print("day:", birthday.day, "month:", birthday.month)
