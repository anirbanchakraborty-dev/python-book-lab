"""Writes a month of invented readings with known faults, and an empty log."""

import random
from datetime import datetime, timedelta
from pathlib import Path

START = datetime(2027, 3, 1)
HOURS = 31 * 24
LOST = {(3, 4), (3, 5), (3, 6), (12, 22), (12, 23), (13, 0), (27, 9)}
LOST_DAY = 20
WRONG = {(9, 14): "31.2", (17, 2): "9.4"}
SPOILED = {(5, 10): "warm", (14, 8): "18,4", (29, 16): ""}
CUT_OFF = (25, 1)
TWICE = (22, 11)


def month(random_numbers: random.Random) -> list[str]:
    """Return the lines of the log."""
    lines = ["time,celsius"]
    day_tenths = 0
    for hours in range(HOURS):
        time = START + timedelta(hours=hours)
        if time.hour == 0:
            day_tenths = random_numbers.randint(-20, 20)
        from_three = abs(time.hour - 15)
        from_three = min(from_three, 24 - from_three)
        tenths = 220 - 5 * from_three + day_tenths + random_numbers.randint(-4, 4)

        place = (time.day, time.hour)
        value = SPOILED.get(place, WRONG.get(place, f"{tenths / 10}"))
        line = f"{time:%Y-%m-%d %H:%M},{value}"
        if place in LOST or time.day == LOST_DAY:
            continue
        lines.append(line[:12] if place == CUT_OFF else line)
        if place == TWICE:
            lines.append(line)
    return lines


if __name__ == "__main__":
    lines = month(random.Random(2027))
    Path("march.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    Path("april.csv").write_text("", encoding="utf-8")
    print("march.csv:", len(lines), "lines")
    print("\n".join(lines[:4]))
    print("april.csv: 0 lines")
