def total(lines):
    """Add the numbers in a list of texts."""
    result = 0
    for number, line in enumerate(lines, start=1):
        try:
            result += int(line)
        except ValueError as error:
            error.add_note(f"This was line {number} of {len(lines)}.")
            raise
    return result


print(total(["12", "7"]))
print(total(["12", "7o", "5"]))
