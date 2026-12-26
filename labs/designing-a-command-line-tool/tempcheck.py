"""Reads the options of the temperature-log checker and prints them back."""

import argparse
import math
import sys


def degrees(text: str) -> float:
    """Turn a text into a temperature, or raise ValueError."""
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"{text} is not a temperature")
    return value


def minutes(text: str) -> int:
    """Turn a text into a number of minutes, up to one day."""
    if not (text.isdecimal() and 1 <= int(text) <= 1440):
        raise argparse.ArgumentTypeError("give a whole number from 1 to 1440")
    return int(text)


def read_options(words: list[str] | None = None) -> argparse.Namespace:
    """Read the options from the words, or from the command line if none are given."""
    parser = argparse.ArgumentParser(
        prog="tempcheck", description="Check the temperature log of one sensor."
    )
    parser.add_argument("log", help="the CSV file to check")
    parser.add_argument(
        "--low", type=degrees, default=10.0, help="lowest right temperature (%(default)s)"
    )
    parser.add_argument(
        "--high", type=degrees, default=30.0, help="highest right temperature (%(default)s)"
    )
    parser.add_argument(
        "--every",
        type=minutes,
        default=60,
        metavar="MINUTES",
        help="time from one reading to the next (%(default)s)",
    )
    options = parser.parse_args(words)
    if options.low > options.high:
        parser.error("--low must not be above --high")
    return options


def main(words: list[str] | None = None) -> int:
    """Print the options back and return the exit code."""
    options = read_options(words)
    print("log:  ", options.log)
    print("low:  ", options.low)
    print("high: ", options.high)
    print("every:", options.every, "minutes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
