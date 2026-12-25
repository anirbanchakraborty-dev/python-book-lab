"""Reads a table of roads from a CSV file."""

import csv

from errors import MapDamaged
from models import Road

COLUMNS = ["road", "from", "to", "km", "minutes"]
LARGEST = 10_000


def read_number(text: str, place: str) -> float:
    """Return a length or a time, which must be more than 0."""
    try:
        number = float(text)
    except ValueError:
        raise MapDamaged(f"{place}: {text!r} is not a number") from None
    if not 0 < number <= LARGEST:
        raise MapDamaged(f"{place}: {text} is not above 0 and at most {LARGEST:,}")
    return number


def read_roads(name: str) -> list[Road]:
    """Return every road of a file."""
    roads = []
    with open(name, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for column in COLUMNS:
            if column not in (reader.fieldnames or []):
                raise MapDamaged(f"{name} has no column called {column}")
        for row in reader:
            place = f"line {reader.line_num} of {name}"
            if not all(row[column] for column in COLUMNS):
                raise MapDamaged(f"{place} lacks a value")
            km = read_number(row["km"], place)
            minutes = read_number(row["minutes"], place)
            roads.append(Road(row["road"], row["from"], row["to"], km, minutes))
    return roads
