"""Starts the first program five times and prints each exit code."""

import subprocess
import sys

for words in [
    ["march.csv"],
    ["march.csv", "--low", "15"],
    ["--help"],
    [],
    ["march.csv", "--every", "0"],
]:
    done = subprocess.run(
        [sys.executable, "tempcheck.py", *words],
        capture_output=True,
        encoding="utf-8",
    )
    print("tempcheck", *words)
    print("  exit code", done.returncode)
    if done.stderr:
        print(" ", done.stderr.splitlines()[-1])
