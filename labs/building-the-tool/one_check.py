"""Runs each check by itself on the example with a gap."""

from pathlib import Path

from tempcheck.checking import check, find_gaps, find_outside, sum_up_days
from tempcheck.reading import read_log

log = read_log(Path("examples/gap.csv"))
for day in sum_up_days(log.readings):
    print(day)
for gap in find_gaps(log.readings, 60):
    print(gap)
print("outside 17 to 30:")
for reading in find_outside(log.readings, 17, 30):
    print(" ", reading)
print("clean from 10 to 30:", check(log, 10, 30, 60).clean)
print("clean with a reading every 240 minutes:", check(log, 10, 30, 240).clean)
