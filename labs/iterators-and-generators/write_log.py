"""Writes a long log, with an error now and then."""

LINES = 200_000

with open("door.log", "w", encoding="utf-8") as log:
    for number in range(1, LINES + 1):
        if number % 1250 == 0:
            log.write(f"{number} ERROR door {number % 7} did not close\n")
        else:
            log.write(f"{number} INFO door {number % 7} closed\n")
print(f"door.log has {LINES:,} lines")
