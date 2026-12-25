from typing import Protocol


class Writer(Protocol):
    """Anything that a text can be written to."""

    def write(self, text: str, /) -> object: ...


def export(totals: dict[str, int], target: Writer) -> None:
    """Write one line for each total."""
    for name, amount in totals.items():
        target.write(f"{name}: {amount}\n")


export({"food": 100, "travel": 60}, "report.txt")
