"""Answers four questions about a year of temperatures."""

from datetime import date, timedelta

import numpy as np
from year_file import read_year

months, temperatures = read_year()


def day_name(place):
    return (date(2025, 1, 1) + timedelta(days=int(place))).isoformat()


print("days:", len(temperatures))
print(f"mean of the year: {temperatures.mean():.1f}")
print("warmest:", temperatures.max(), "on", day_name(temperatures.argmax()))
print("coldest:", temperatures.min(), "on", day_name(temperatures.argmin()))
print("days above 25:", (temperatures > 25).sum())
print("days below 0:", (temperatures < 0).sum())
summer = (months >= 6) & (months <= 8)
print(f"mean from June to August: {temperatures[summer].mean():.1f}")

rises = temperatures[1:] - temperatures[:-1]
print(f"largest rise in one day: {rises.max():.1f}, to", day_name(rises.argmax() + 1))
print("days warmer than the day before:", np.count_nonzero(rises > 0))
