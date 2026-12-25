"""Extension: suggests a town when a name is misspelled."""

import sys
from difflib import get_close_matches
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from road_map import RoadMap  # noqa: E402
from storage import read_roads  # noqa: E402


def changes(first: str, second: str) -> int:
    """Return the fewest letters to add, remove or replace."""
    above = list(range(len(second) + 1))
    for i, a in enumerate(first, 1):
        row = [i]
        for j, b in enumerate(second, 1):
            row.append(min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (a != b)))
        above = row
    return above[-1]


def suggest(name: str, towns: list[str]) -> str | None:
    """Return the nearest town name, or None if a third of it is wrong."""
    nearest = min(towns, key=lambda town: changes(name.lower(), town.lower()))
    wrong = changes(name.lower(), nearest.lower())
    return nearest if wrong * 3 <= len(nearest) else None


def main() -> None:
    towns = RoadMap(read_roads("island.csv")).towns()
    for name in ["Harbour", "Rokport", "greenfeild", "Summit", "Paris"]:
        ready = get_close_matches(name, towns, n=1)
        print(f"{name}: {suggest(name, towns)}, difflib: {ready}")


if __name__ == "__main__":
    main()
