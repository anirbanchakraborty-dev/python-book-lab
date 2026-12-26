"""Installs the finished tool, runs it on two months and checks the answers."""

import subprocess
import tempfile
from pathlib import Path

from installing import WHEEL, find_command, install

with tempfile.TemporaryDirectory() as folder:
    environment = Path(folder) / "environment"
    install(WHEEL, environment)
    command = find_command(environment, "tempcheck")
    results = []
    for name in ["march.csv", "april.csv"]:
        done = subprocess.run([command, name], capture_output=True, encoding="utf-8")
        results.append(done)
        print("$ tempcheck", name)
        print(done.stdout + done.stderr, end="")
        print("exit code", done.returncode)
        print()

days, _, problems = results[0].stdout.partition("\n\n")
known = Path("known.txt").read_text(encoding="utf-8")
print("The faults put into March were found:", problems == known)

readings = sum(int(line.split()[-1]) for line in days.splitlines()[1:])
missing = sum(int(line.split()[-2]) for line in known.splitlines() if "missing" in line)
print(f"{readings} readings and {missing} missing make {readings + missing}")
print("31 days of 24 hours make", 31 * 24)
