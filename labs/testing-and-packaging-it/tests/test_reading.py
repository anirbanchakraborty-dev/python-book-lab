"""Tests what the description says about the lines of a log."""

from datetime import datetime

import pytest

from tempcheck.reading import BadLine, LogError, Reading, read_lines, read_log

SIX = "2027-03-01 06:00,18.4"


def test_good_line_becomes_a_reading():
    items = list(read_lines(["time,celsius", SIX]))
    assert items == [Reading(datetime(2027, 3, 1, 6, 0), 18.4)]


@pytest.mark.parametrize(
    ("line", "reason"),
    [
        ("2027-03-01 07:00,warm", "'warm' is not a temperature"),
        ("2027-03-01 27:00,18.4", "'2027-03-01 27:00' is not a time"),
        ("2027-03-01 07:00", "1 value instead of 2"),
        ("2027-03-01 05:00,18.4", "the time is not after the reading before it"),
    ],
)
def test_bad_line_has_its_number_and_reason(line, reason):
    items = list(read_lines(["time,celsius", SIX, line]))
    assert items[1:] == [BadLine(3, reason)]


@pytest.mark.parametrize(
    "text", ["", "time,celsius\n", f"{SIX}\n", "time,celsius\nx\n"]
)
def test_log_without_a_good_reading_is_an_error(tmp_path, text):
    path = tmp_path / "log.csv"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(LogError):
        read_log(path)
