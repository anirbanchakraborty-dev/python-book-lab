"""Turns findings into the lines of a report."""

from collections.abc import Iterator
from datetime import datetime

from tempcheck.checking import Findings


def clock(time: datetime) -> str:
    """Write a time as it stands in the log."""
    return time.isoformat(" ", "minutes")


def report(findings: Findings, low: float, high: float) -> Iterator[str]:
    """Yield the report line by line."""
    yield "Day         Lowest  Highest  Average  Readings"
    for day in findings.days:
        yield (
            f"{day.date}{day.lowest:>8.1f}{day.highest:>9.1f}"
            f"{day.average:>9.1f}{day.readings:>10}"
        )
    yield ""
    yield f"Gaps: {len(findings.gaps)}"
    for gap in findings.gaps:
        yield f"  {clock(gap.start)} to {clock(gap.end)}, {gap.missing} missing"
    yield f"Outside {low} to {high}: {len(findings.outside)}"
    for reading in findings.outside:
        yield f"  {clock(reading.time)}, {reading.celsius}"
    yield f"Bad lines: {len(findings.bad_lines)}"
    for line in findings.bad_lines:
        yield f"  line {line.number}: {line.reason}"
