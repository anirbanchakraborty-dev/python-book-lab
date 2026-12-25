from abc import ABC, abstractmethod


class Exporter(ABC):
    """Turns totals into text, in a form that each subclass decides."""

    def export(self, totals: dict[str, int]) -> str:
        """Return the text for all totals."""
        return "\n".join(self.line(name, totals[name]) for name in totals)

    @abstractmethod
    def line(self, name: str, amount: int) -> str:
        """Return the text for one total."""


class PlainExporter(Exporter):
    """Writes lines for a person to read."""

    def line(self, name: str, amount: int) -> str:
        return f"{name:<8}{amount:>5}"


class CsvExporter(Exporter):
    """Writes lines for a table."""

    def line(self, name: str, amount: int) -> str:
        return f"{name},{amount}"


for exporter in [PlainExporter(), CsvExporter()]:
    print(exporter.export({"food": 100, "travel": 60}))
