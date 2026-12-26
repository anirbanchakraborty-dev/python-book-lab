"""Starts another program, waits for it and reads what it printed."""

import subprocess
import sys

for name in ["letter.txt", "leter.txt"]:
    done = subprocess.run(
        [sys.executable, "count_words.py", name],
        capture_output=True,
        encoding="utf-8",
    )
    print(name)
    print("  exit code:", done.returncode)
    print("  printed:  ", repr(done.stdout))
    print("  complaint:", repr(done.stderr))
    if done.returncode == 0:
        print("  as a number:", int(done.stdout) + 1, "is one more")
