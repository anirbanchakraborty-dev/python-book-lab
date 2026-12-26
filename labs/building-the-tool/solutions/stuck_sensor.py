"""Finds a sensor that sends the same value again and again."""

from collections.abc import Iterator

from tempcheck.reading import Reading, read_row


def find_stuck(readings: list[Reading], least: int) -> Iterator[list[Reading]]:
    """Yield each run of at least so many equal temperatures."""
    run: list[Reading] = []
    for reading in readings:
        if run and reading.celsius != run[-1].celsius:
            if len(run) >= least:
                yield run
            run = []
        run.append(reading)
    if run and len(run) >= least:
        yield run


values = [18.4, 18.1, 18.1, 17.9, 17.9, 17.9, 17.9, 18.0, 18.2, 18.2, 18.2]
readings = [
    read_row([f"2027-03-01 {hour:02}:00", str(value)])
    for hour, value in enumerate(values)
]
for run in find_stuck(readings, 3):
    print(f"{run[0].time.hour}:00 to {run[-1].time.hour}:00, {len(run)} times {run[0].celsius}")
print("in an empty list:", list(find_stuck([], 3)))
