MARKS = ".,?!:;\"'()"


def clean(piece):
    """Return a piece of text in small letters, without marks at its ends."""
    return piece.strip(MARKS).lower()


assert clean("The") == "the"
assert clean('today?"') == "today"
assert clean("don't") == "don't"
assert clean("--") == "--"
assert clean("...") == ""
print("Every check passed.")
