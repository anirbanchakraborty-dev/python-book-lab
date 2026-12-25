def long_lines(lines):
    """Return the lines that are too long for a narrow page."""
    width = 40
    return [line for line in lines if len(line) > len(width)]


print("The file has run.")
