"""Reads an option that takes no value."""

import argparse

parser = argparse.ArgumentParser(prog="quiet")
parser.add_argument("log", help="the CSV file to check")
parser.add_argument(
    "--quiet", action="store_true", help="print nothing and only give the exit code"
)
options = parser.parse_args()
if not options.quiet:
    print("The report on", options.log, "would come here.")
