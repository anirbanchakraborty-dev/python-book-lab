"""Reads a temperature log into good readings and bad lines."""

import csv
import math
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

FIRST_LINE = ["time", "celsius"]
TIME_FORM = "%Y-%m-%d %H:%M"


class LogError(Exception):
    """A log that cannot be checked at all."""


@dataclass(frozen=True)
class Reading:
    """One temperature and the time it was measured."""

    time: datetime
    celsius: float


@dataclass(frozen=True)
class BadLine:
    """A line that is not a good reading, and the reason."""

    number: int
    reason: str


@dataclass(frozen=True)
class Log:
    """Everything a log file holds."""

    readings: list[Reading]
    bad_lines: list[BadLine]


def degrees(text: str) -> float:
    """Turn a text into a temperature, or raise ValueError."""
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"{text} is not a temperature")
    return value


def read_row(row: list[str]) -> Reading:
    """Turn the values of one line into a reading, or raise ValueError."""
    if len(row) != 2:
        values = "1 value" if len(row) == 1 else f"{len(row)} values"
        raise ValueError(f"{values} instead of 2")
    try:
        time = datetime.strptime(row[0], TIME_FORM)
    except ValueError:
        raise ValueError(f"{row[0]!a} is not a time") from None
    try:
        celsius = degrees(row[1])
    except ValueError:
        raise ValueError(f"{row[1]!a} is not a temperature") from None
    return Reading(time, celsius)


def read_lines(lines: Iterable[str]) -> Iterator[Reading | BadLine]:
    """Yield a reading or a bad line for each line after the first."""
    rows = csv.reader(lines, quoting=csv.QUOTE_NONE)
    first = next(rows, None)
    if first is None:
        raise LogError("the file is empty")
    if first != FIRST_LINE:
        raise LogError("the first line is not time,celsius")
    last_time = datetime.min
    for row in rows:
        if not row:
            continue
        try:
            reading = read_row(row)
            if reading.time <= last_time:
                raise ValueError("the time is not after the reading before it")
        except ValueError as error:
            yield BadLine(rows.line_num, str(error))
        else:
            last_time = reading.time
            yield reading


def read_log(path: Path) -> Log:
    """Read a whole file, or raise LogError if nothing in it can be checked."""
    readings = []
    bad_lines = []
    try:
        with open(path, encoding="utf-8-sig", newline="") as file:
            for item in read_lines(file):
                if isinstance(item, BadLine):
                    bad_lines.append(item)
                else:
                    readings.append(item)
    except OSError as error:
        raise LogError(f"the file cannot be read: {error.strerror}") from error
    except (UnicodeDecodeError, csv.Error) as error:
        raise LogError("the file is not a text file of values") from error
    if not readings:
        if not bad_lines:
            raise LogError("the file has a first line and no readings")
        first = bad_lines[0]
        raise LogError(f"there is no good reading, see line {first.number}: {first.reason}")
    return Log(readings, bad_lines)
