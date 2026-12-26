"""Draws the books read in each month, months without a book included."""

import sys
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw into a file, and open no window

import matplotlib.pyplot as plt  # noqa: E402

sys.path.append(str(Path(__file__).resolve().parent.parent))

from storage import ReadingList  # noqa: E402


def count_months(days: list[date]) -> dict[str, int]:
    """Return the number of days in each month from the first to the last."""
    if not days:
        return {}
    first, last = min(days), max(days)
    counts = {}
    for month in range(first.year * 12 + first.month, last.year * 12 + last.month + 1):
        year, number = divmod(month - 1, 12)
        counts[f"{year}-{number + 1:02}"] = 0
    for day in days:
        counts[f"{day:%Y-%m}"] += 1
    return counts


def draw(counts: dict[str, int], path: Path) -> None:
    """Save a bar for each month."""
    figure, axes = plt.subplots(figsize=(6, 4))
    bars = axes.bar(list(counts), list(counts.values()), color="tab:green")
    axes.bar_label(bars)
    axes.set_title("Books read in each month")
    axes.set_ylabel("Books")
    axes.set_ylim(0, max(counts.values()) + 1)
    figure.savefig(path, dpi=100)
    plt.close(figure)


if __name__ == "__main__":
    books = ReadingList(Path("books.db")).books()
    counts = count_months([book.read_on for book in books if book.read_on])
    for month, count in counts.items():
        print(month, count)
    if counts:
        draw(counts, Path("months.png"))
        print("saved months.png:", Path("months.png").stat().st_size > 0)
