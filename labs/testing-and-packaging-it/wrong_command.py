"""Tries the folder and then the installed package, built with one wrong name."""

import subprocess
import sys
import tempfile
from pathlib import Path

from installing import find_command, install

HERE = Path(__file__).resolve().parent
GOOD = HERE / "examples" / "good.csv"

print("The folder, with python3 -m tempcheck:")
done = subprocess.run(
    [sys.executable, "-m", "tempcheck", GOOD],
    cwd=HERE / "src",
    capture_output=True,
    encoding="utf-8",
)
print("  exit code", done.returncode)
print(" ", done.stdout.splitlines()[1])

print("The installed command, tempcheck:")
with tempfile.TemporaryDirectory() as folder:
    environment = Path(folder) / "environment"
    install(HERE / "mistake" / "tempcheck-1.0.0-py3-none-any.whl", environment)
    done = subprocess.run(
        [find_command(environment, "tempcheck"), GOOD],
        capture_output=True,
        encoding="utf-8",
    )
print("  exit code", done.returncode)
print(" ", done.stderr.splitlines()[-1].partition(" (")[0])
