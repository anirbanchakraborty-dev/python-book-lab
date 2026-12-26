"""Tries to test both readers. Only one of them hands back a bad line."""

from pathlib import Path

from printing_reader import read_and_print
from tempcheck.reading import BadLine, read_log

PATH = Path("examples/bad_line.csv")
WARM = BadLine(3, "'warm' is not a temperature")


def test_reader_that_returns():
    assert WARM in read_log(PATH).bad_lines


def test_reader_that_prints():
    assert WARM in read_and_print(PATH)
