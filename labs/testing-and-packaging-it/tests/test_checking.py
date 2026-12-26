"""Tests what the description says about gaps and the range."""

from datetime import datetime, timedelta

import pytest

from tempcheck.checking import find_gaps, find_outside
from tempcheck.reading import Reading

START = datetime(2027, 3, 1, 6, 0)


@pytest.mark.parametrize(
    ("apart", "missing"), [(5, 0), (60, 0), (61, 1), (90, 1), (120, 1), (240, 3)]
)
def test_missing_readings_are_counted(apart, missing):
    readings = [Reading(START, 18.4), Reading(START + timedelta(minutes=apart), 18.0)]
    assert sum(gap.missing for gap in find_gaps(readings, 60)) == missing


def test_one_reading_has_no_gap():
    assert list(find_gaps([Reading(START, 18.4)], 60)) == []


def test_ends_of_the_range_are_right():
    readings = [Reading(START, celsius) for celsius in [9.9, 10.0, 30.0, 30.1]]
    outside = find_outside(readings, 10.0, 30.0)
    assert [reading.celsius for reading in outside] == [9.9, 30.1]
