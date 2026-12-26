"""Settles six more lines of a log. Each follows a good reading of 06:00."""

EXAMPLES = [
    ("2027-03-01 06:00,18.4", "bad: the time is not after the reading before it"),
    ("2027-03-01 05:00,18.4", "bad: the time is not after the reading before it"),
    ("2027-03-01 07:00,18,4", "bad: three values, because of the decimal comma"),
    ("2027-03-01 07:00,", "bad: an empty text is not a temperature"),
    ("2027-03-01 07:00,nan", "bad: nan is not a temperature, though float() takes it"),
    ("", "passed over: many editors leave an empty last line"),
]

if __name__ == "__main__":
    for line, decision in EXAMPLES:
        print(f"{line:<24}{decision}")
