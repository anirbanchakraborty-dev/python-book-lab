"""Reads a log in Celsius or in Fahrenheit, as its first line says."""

from collections.abc import Iterator
from dataclasses import replace

from tempcheck.reading import BadLine, Reading, read_lines


def to_celsius(fahrenheit: float) -> float:
    """Turn degrees Fahrenheit into degrees Celsius."""
    return (fahrenheit - 32) * 5 / 9


def read_either(lines: list[str]) -> Iterator[Reading | BadLine]:
    """Yield readings in Celsius, whichever unit the log is in."""
    if not lines or lines[0].strip() != "time,fahrenheit":
        yield from read_lines(lines)
        return
    for item in read_lines(["time,celsius", *lines[1:]]):
        if isinstance(item, Reading):
            item = replace(item, celsius=round(to_celsius(item.celsius), 2))
        yield item


celsius = ["time,celsius", "2027-03-01 00:00,18.5", "2027-03-01 01:00,30"]
fahrenheit = [
    "time,fahrenheit",
    "2027-03-01 00:00,65.3",
    "2027-03-01 01:00,86",
    "2027-03-01 02:00,warm",
]
for lines in [celsius, fahrenheit]:
    print(lines[0])
    for item in read_either(lines):
        print(" ", item)
