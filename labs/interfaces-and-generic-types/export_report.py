import sys
from typing import Protocol


class Writer(Protocol):
    """Anything that a text can be written to."""

    def write(self, text: str, /) -> object: ...


class Collector:
    """Keeps every text in a list."""

    def __init__(self) -> None:
        self.texts: list[str] = []

    def write(self, text: str, /) -> None:
        """Keep one more text."""
        self.texts.append(text)


def export(totals: dict[str, int], target: Writer) -> None:
    """Write one line for each total."""
    for name, amount in totals.items():
        target.write(f"{name}: {amount}\n")


totals = {"food": 100, "travel": 60}

export(totals, sys.stdout)

with open("report.txt", "w", encoding="utf-8") as file:
    export(totals, file)
with open("report.txt", encoding="utf-8") as file:
    print(file.read(), end="")

collector = Collector()
export(totals, collector)
print(collector.texts)
