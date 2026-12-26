"""Installs the tool in a clean environment and uses its command."""

import subprocess
import tempfile
from pathlib import Path

from installing import WHEEL, find_command, install

with tempfile.TemporaryDirectory() as folder:
    environment = Path(folder) / "environment"
    install(WHEEL, environment)
    command = find_command(environment, "tempcheck")
    for name in ["bad_line.csv", "empty.csv"]:
        print("$ tempcheck", name)
        done = subprocess.run(
            [command, name], cwd="examples", capture_output=True, encoding="utf-8"
        )
        print(done.stdout + done.stderr, end="")
        print("exit code", done.returncode)
        print()
