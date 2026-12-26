"""Reads one good line into a data class, and then two bad ones."""

from tempcheck.reading import read_row

reading = read_row(["2027-03-01 06:00", "18.4"])
print(reading)
print(reading.time.date(), reading.celsius + 1)

for row in [["2027-03-01 06:00", "warm"], ["2027-03-01 26:00", "18.4"]]:
    try:
        print(read_row(row))
    except ValueError as error:
        print("ValueError:", error)
