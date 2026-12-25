import json
from abc import ABC, abstractmethod
from pathlib import Path


class Storage(ABC):
    """A place that keeps numbers under names."""

    @abstractmethod
    def save(self, name: str, value: int) -> None:
        """Keep a number under a name."""

    @abstractmethod
    def load(self, name: str) -> int:
        """Return the number under a name, or 0 if there is none."""


class MemoryStorage(Storage):
    """Keeps the numbers until the program ends."""

    def __init__(self) -> None:
        self._values: dict[str, int] = {}

    def save(self, name: str, value: int) -> None:
        self._values[name] = value

    def load(self, name: str) -> int:
        return self._values.get(name, 0)


class FileStorage(Storage):
    """Keeps the numbers in a JSON file."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def _read(self) -> dict[str, int]:
        """Return everything in the file."""
        if not self._path.exists():
            return {}
        values: dict[str, int] = json.loads(self._path.read_text(encoding="utf-8"))
        return values

    def save(self, name: str, value: int) -> None:
        values = self._read()
        values[name] = value
        self._path.write_text(json.dumps(values), encoding="utf-8")

    def load(self, name: str) -> int:
        return self._read().get(name, 0)


def count_visit(storage: Storage, visitor: str) -> int:
    """Add one visit and return how many there have been."""
    visits = storage.load(visitor) + 1
    storage.save(visitor, visits)
    return visits


path = Path("visits.json")
for storage in [MemoryStorage(), FileStorage(path)]:
    count_visit(storage, "Anna")
    count_visit(storage, "Omar")
    print(type(storage).__name__, count_visit(storage, "Anna"))

print(path.read_text(encoding="utf-8"))
print("A new MemoryStorage:", MemoryStorage().load("Anna"))
print("A new FileStorage:", FileStorage(path).load("Anna"))
