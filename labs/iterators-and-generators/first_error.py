"""Reads a long log one line at a time and stops at the first error."""

lines_read = 0


def log_lines(name):
    """Give the lines of a file one at a time, without the line end."""
    global lines_read
    with open(name, encoding="utf-8") as log:
        for line in log:
            lines_read += 1
            yield line.rstrip("\n")


def errors(lines):
    """Give only the lines that report an error."""
    for line in lines:
        if " ERROR " in line:
            yield line


found = errors(log_lines("door.log"))
print("lines read before the first next():", lines_read)
print("first error:", next(found))
print(f"lines read: {lines_read:,}")
print("second error:", next(found))
print(f"lines read: {lines_read:,}")
found.close()
