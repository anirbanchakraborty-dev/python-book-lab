"""Reads the file of a year into two arrays. The other solutions import it."""

import csv
from pathlib import Path

import numpy as np

PATH = Path(__file__).parent.parent / "year.csv"


def read_year():
    """Return the month of each day and its temperature."""
    with PATH.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    months = np.array([int(row["date"][5:7]) for row in rows])
    temperatures = np.array([float(row["temperature"]) for row in rows])
    return months, temperatures
