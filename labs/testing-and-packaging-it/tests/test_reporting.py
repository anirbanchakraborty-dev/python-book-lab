"""Compares each report with the example written before the code."""

from pathlib import Path

import pytest

from tempcheck.checking import check
from tempcheck.reading import read_log
from tempcheck.reporting import report

EXAMPLES = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize("name", ["good", "gap", "outside", "bad_line"])
def test_report_is_the_one_written_by_hand(name):
    findings = check(read_log(EXAMPLES / f"{name}.csv"), 10.0, 30.0, 60)
    expected = (EXAMPLES / f"{name}.txt").read_text(encoding="utf-8")
    assert list(report(findings, 10.0, 30.0)) == expected.splitlines()
