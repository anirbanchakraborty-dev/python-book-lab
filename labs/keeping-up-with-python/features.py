"""Prints which newer features this Python has, by trying each one."""

import sys

FEATURES = [
    ("3.12", "a type alias", "type Marks = list[int]"),
    ("3.12", "itertools.batched()", "from itertools import batched"),
    ("3.13", "copy.replace()", "from copy import replace"),
    ("3.13", "warnings.deprecated()", "from warnings import deprecated"),
    ("3.14", "a template string", "t'{1 + 1}'"),
    ("3.14", "date.strptime()", "from datetime import date\ndate.strptime"),
    ("3.14", "heapq.heappush_max()", "from heapq import heappush_max"),
    ("3.15", "a lazy import", "lazy import json"),
    ("3.15", "a star in a comprehension", "[*row for row in [[5], [8]]]"),
    ("3.15", "frozendict", "frozendict(tea=2)"),
]

print(f"Python {sys.version_info.major}.{sys.version_info.minor}")
for arrived, name, text in FEATURES:
    try:
        exec(text, {})
    except (SyntaxError, ImportError, NameError, AttributeError) as error:
        answer = f"no, {type(error).__name__}"
    else:
        answer = "yes"
    print(f"{arrived}  {name:<26} {answer}")
