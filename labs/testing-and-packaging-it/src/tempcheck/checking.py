"""Finds what a temperature log shows: its days, gaps and wrong temperatures."""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from itertools import pairwise

from tempcheck.reading import BadLine, Log, Reading


@dataclass(frozen=True)
class Day:
    """The temperatures of one day in short."""

    date: date
    lowest: float
    highest: float
    average: float
    readings: int


@dataclass(frozen=True)
class Gap:
    """Two neighboring readings that are too far apart."""

    start: datetime
    end: datetime
    missing: int


@dataclass(frozen=True)
class Findings:
    """Everything the report tells."""

    days: list[Day]
    gaps: list[Gap]
    outside: list[Reading]
    bad_lines: list[BadLine]

    @property
    def clean(self) -> bool:
        """Say whether there is nothing to report."""
        return not (self.gaps or self.outside or self.bad_lines)


def sum_up_days(readings: list[Reading]) -> list[Day]:
    """Return one Day for each date that has a reading."""
    by_date: dict[date, list[float]] = {}
    for reading in readings:
        by_date.setdefault(reading.time.date(), []).append(reading.celsius)
    return [
        Day(day, min(values), max(values), sum(values) / len(values), len(values))
        for day, values in by_date.items()
    ]


def find_gaps(readings: list[Reading], every: int) -> Iterator[Gap]:
    """Yield each place where a reading is missing."""
    for before, after in pairwise(readings):
        apart = (after.time - before.time) // timedelta(minutes=1)
        missing = (apart - 1) // every
        if missing:
            yield Gap(before.time, after.time, missing)


def find_outside(readings: list[Reading], low: float, high: float) -> Iterator[Reading]:
    """Yield each reading below the lowest or above the highest right temperature."""
    for reading in readings:
        if not low <= reading.celsius <= high:
            yield reading


def check(log: Log, low: float, high: float, every: int) -> Findings:
    """Put every check of a log together."""
    return Findings(
        sum_up_days(log.readings),
        list(find_gaps(log.readings, every)),
        list(find_outside(log.readings, low, high)),
        log.bad_lines,
    )
