"""Writes the findings as JSON, for another program to read."""

import json
from pathlib import Path

from tempcheck.checking import Findings, check
from tempcheck.reading import read_log
from tempcheck.reporting import clock


def json_report(findings: Findings) -> str:
    """Return the findings as a JSON text."""
    data = {
        "clean": findings.clean,
        "days": [
            {
                "date": day.date.isoformat(),
                "lowest": day.lowest,
                "highest": day.highest,
                "average": round(day.average, 2),
                "readings": day.readings,
            }
            for day in findings.days
        ],
        "gaps": [
            {"start": clock(gap.start), "end": clock(gap.end), "missing": gap.missing}
            for gap in findings.gaps
        ],
        "outside": [
            {"time": clock(reading.time), "celsius": reading.celsius}
            for reading in findings.outside
        ],
        "bad_lines": [
            {"line": line.number, "reason": line.reason} for line in findings.bad_lines
        ],
    }
    return json.dumps(data, indent=2)


if __name__ == "__main__":
    log = read_log(Path("examples/bad_line.csv"))
    print(json_report(check(log, 10.0, 30.0, 60)))
