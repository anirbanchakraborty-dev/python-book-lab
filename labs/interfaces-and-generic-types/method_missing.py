from abc import ABC, abstractmethod


class Exporter(ABC):
    """Turns totals into text, in a form that each subclass decides."""

    @abstractmethod
    def line(self, name: str, amount: int) -> str:
        """Return the text for one total."""


class CsvExporter(Exporter):
    """Writes lines for a table."""

    def lines(self, name: str, amount: int) -> str:
        return f"{name},{amount}"


exporter = CsvExporter()
print(exporter.lines("food", 100))
