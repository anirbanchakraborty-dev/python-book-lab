from abc import ABC, abstractmethod


class Exporter(ABC):
    """Turns totals into text, in a form that each subclass decides."""

    @abstractmethod
    def line(self, name: str, amount: int) -> str:
        """Return the text for one total."""


exporter = Exporter()
