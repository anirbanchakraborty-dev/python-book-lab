"""Predicts which of two programs keeps a whole file in memory."""

import tracemalloc
from pathlib import Path

path = Path("letters.txt")
path.write_text("a line of a long letter\n" * 20_000, encoding="utf-8")


def whole_file():
    lines = path.read_text(encoding="utf-8").splitlines()
    return max(len(line) for line in lines)


def line_by_line():
    with path.open(encoding="utf-8") as file:
        return max(len(line.rstrip("\n")) for line in file)


print(f"the file has {path.stat().st_size:,} bytes")
for function in [whole_file, line_by_line]:
    tracemalloc.start()
    longest = function()
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{function.__name__}: longest {longest}, at most {most:,} bytes")
