"""Saves a long page in a file, piece by piece, and never leaves half a file."""

import shutil
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

sys.path.append(str(Path(__file__).resolve().parent.parent))

from town_server import running  # noqa: E402


def save(address, path):
    """Write the page under another name first and rename it when it is whole."""
    part = path.with_name(path.name + ".part")
    try:
        with urlopen(address, timeout=5) as reply, open(part, "wb") as file:
            shutil.copyfileobj(reply, file)
            expected = int(reply.headers["Content-Length"])
        if part.stat().st_size != expected:
            raise OSError(f"{path.name} is not whole")
        part.replace(path)
    finally:
        part.unlink(missing_ok=True)


story = Path("story.txt")
with running() as town:
    save(f"{town.address}/story", story)
    print("lines:", len(story.read_text(encoding="utf-8").splitlines()))
    try:
        save(f"{town.address}/no-story", story)
    except URLError as error:
        print("refused:", error)
print("lines still there:", len(story.read_text(encoding="utf-8").splitlines()))
print("files:", sorted(path.name for path in Path().glob("story*")))
