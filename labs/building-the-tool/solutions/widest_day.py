"""Finds the day whose temperature changed most."""

from pathlib import Path

from tempcheck.checking import Day, sum_up_days
from tempcheck.reading import read_log


def spread(day: Day) -> float:
    """Return how far the highest temperature is above the lowest."""
    return day.highest - day.lowest


for name in ["gap.csv", "outside.csv"]:
    days = sum_up_days(read_log(Path("examples") / name).readings)
    widest = max(days, key=spread)
    print(f"{name:<13}{widest.date}  {spread(widest):.1f} degrees")
