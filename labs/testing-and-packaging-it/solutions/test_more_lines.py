"""Tests the six lines settled in the exercises on the design."""

import pytest

from tempcheck.reading import BadLine, read_lines

GOOD = "2027-03-01 06:00,18.4"
NOT_AFTER = "the time is not after the reading before it"


@pytest.mark.parametrize(
    ("line", "reasons"),
    [
        ("2027-03-01 06:00,18.4", [NOT_AFTER]),
        ("2027-03-01 05:00,18.4", [NOT_AFTER]),
        ("2027-03-01 07:00,18,4", ["3 values instead of 2"]),
        ("2027-03-01 07:00,", ["'' is not a temperature"]),
        ("2027-03-01 07:00,nan", ["'nan' is not a temperature"]),
        ("", []),
    ],
)
def test_line_after_a_good_one(line, reasons):
    items = list(read_lines(["time,celsius", GOOD, line]))
    assert items[1:] == [BadLine(3, reason) for reason in reasons]
