"""Adds two pages to the bakery, without a change to its handler."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from pages import PAGES, Bakery, page, whole_page  # noqa: E402
from serving import serve  # noqa: E402

HOURS = {"Monday": "7 to 12", "Saturday": "8 to 14"}


@page("/hours")
def hours():
    rows = "\n".join(f"<li>{day}: {time}</li>" for day, time in HOURS.items())
    return whole_page("Opening hours", f"<ul>\n{rows}\n</ul>")


@page("/map")
def site_map():
    links = "\n".join(f'<li><a href="{path}">{path}</a></li>' for path in PAGES)
    return whole_page("All pages", f"<ul>\n{links}\n</ul>")


class BiggerBakery(Bakery):
    """The same handler under a new name."""


if __name__ == "__main__":
    serve(BiggerBakery)
