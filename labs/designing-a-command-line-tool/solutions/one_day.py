"""Reads an option that holds a date."""

import argparse
from datetime import date


def day(text: str) -> date:
    """Turn a text into a date, with a message that shows the right form."""
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text} is not a day such as 2027-03-05") from None


parser = argparse.ArgumentParser(prog="one_day")
parser.add_argument("--day", type=day, help="report this day alone")
options = parser.parse_args()
if options.day is None:
    print("every day")
else:
    print("only", options.day)
