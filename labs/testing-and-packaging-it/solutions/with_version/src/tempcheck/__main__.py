"""Runs the temperature-log checker from the command line."""

import argparse
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from tempcheck.checking import check
from tempcheck.reading import LogError, degrees, read_log
from tempcheck.reporting import report


def minutes(text: str) -> int:
    """Turn a text into a number of minutes, up to one day."""
    if not (text.isdecimal() and 1 <= int(text) <= 1440):
        raise argparse.ArgumentTypeError("give a whole number from 1 to 1440")
    return int(text)


def installed_version() -> str:
    """Return the version that pip recorded, which pyproject.toml gave it."""
    try:
        return version("tempcheck")
    except PackageNotFoundError:
        return "that is not installed"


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
    parser.add_argument(
        "--version", action="version", version=f"tempcheck {installed_version()}"
    )
    options = parser.parse_args(words)
    if options.low > options.high:
        parser.error("--low must not be above --high")
    return options


def main(words: list[str] | None = None) -> int:
    """Check a log, print the report and return the exit code."""
    options = read_options(words)
    try:
        log = read_log(Path(options.log))
    except LogError as error:
        print(f"tempcheck: {options.log}: {error}", file=sys.stderr)
        return 2
    findings = check(log, options.low, options.high, options.every)
    for line in report(findings, options.low, options.high):
        print(line)
    return 0 if findings.clean else 1


if __name__ == "__main__":
    sys.exit(main())
