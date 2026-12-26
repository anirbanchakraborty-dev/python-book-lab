"""Turns a failed program, a slow one and a missing one into exceptions."""

import subprocess
import sys

COMMANDS = [
    [sys.executable, "count_words.py", "leter.txt"],
    [sys.executable, "-c", "import time; time.sleep(60)"],
    ["no-such-program"],
]

for command in COMMANDS:
    try:
        subprocess.run(command, capture_output=True, check=True, timeout=2)
    except subprocess.CalledProcessError as error:
        print("CalledProcessError, exit code", error.returncode)
    except subprocess.TimeoutExpired as error:
        print("TimeoutExpired, stopped after", error.timeout, "seconds")
    except FileNotFoundError:
        print("FileNotFoundError, no program called", command[0])
