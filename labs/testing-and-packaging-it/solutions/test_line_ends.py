"""Tests that other line ends and a mark at the start give the same log."""

import pytest

from tempcheck.reading import read_log

LINES = ["time,celsius", "2027-03-01 00:00,18.4", "2027-03-01 01:00,warm", ""]


@pytest.mark.parametrize("line_end", ["\n", "\r\n"])
@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_line_ends_and_encoding_change_nothing(tmp_path, line_end, encoding):
    path = tmp_path / "log.csv"
    path.write_bytes(line_end.join(LINES).encode(encoding))
    log = read_log(path)
    assert [reading.celsius for reading in log.readings] == [18.4]
    assert [line.number for line in log.bad_lines] == [3]
