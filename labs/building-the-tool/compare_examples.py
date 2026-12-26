"""Compares the report of each example with the one written by hand."""

from pathlib import Path

from tempcheck.checking import check
from tempcheck.reading import read_log
from tempcheck.reporting import report

for name in ["good", "gap", "outside", "bad_line"]:
    findings = check(read_log(Path(f"examples/{name}.csv")), 10.0, 30.0, 60)
    printed = list(report(findings, 10.0, 30.0))
    expected = Path(f"examples/{name}.txt").read_text(encoding="utf-8").splitlines()
    print(f"{name:<10}{'as written by hand' if printed == expected else 'different'}")
