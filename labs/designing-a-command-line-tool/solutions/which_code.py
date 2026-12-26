"""Chooses the exit code from what was read and what was found."""


def exit_code(readings: int, gaps: int, outside: int, bad_lines: int) -> int:
    """Return 0 for a clean log, 1 for a finding and 2 for a log not checked."""
    if readings == 0:
        return 2
    if gaps or outside or bad_lines:
        return 1
    return 0


print("readings  gaps  outside  bad lines  exit code")
for counts in [
    (24, 0, 0, 0),
    (21, 1, 0, 0),
    (24, 0, 2, 0),
    (23, 1, 0, 1),
    (0, 0, 0, 0),
    (0, 0, 0, 5),
]:
    readings, gaps, outside, bad_lines = counts
    print(f"{readings:>8}{gaps:>6}{outside:>9}{bad_lines:>11}{exit_code(*counts):>11}")
