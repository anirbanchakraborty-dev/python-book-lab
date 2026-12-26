"""Asks again after a failure that may pass, with a longer wait each time."""

import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

sys.path.append(str(Path(__file__).resolve().parent.parent))

from town_server import running  # noqa: E402


def may_pass(error):
    """Return True if the same request could work a little later."""
    if isinstance(error, HTTPError):
        return error.code == 503
    return isinstance(error, (URLError, TimeoutError))


def get(address, tries=4, wait=0.1, timeout=1):
    """Return the text at an address, trying a few times."""
    for number in range(1, tries + 1):
        try:
            with urlopen(address, timeout=timeout) as reply:
                return reply.read().decode("utf-8")
        except OSError as error:
            what = getattr(error, "code", type(error).__name__)
            if isinstance(error, HTTPError):
                error.close()
            if number == tries or not may_pass(error):
                print(f"  try {number}: {what}, giving up")
                raise
            print(f"  try {number}: {what}, waiting {wait:.1f} seconds")
            time.sleep(wait)
            wait *= 2


with running() as town:
    for path in ["/busy", "/nothing", "/silent"]:
        print(path)
        try:
            print("  answer:", get(town.address + path).strip())
        except OSError:
            print("  no answer")
    print("requests the server saw:", len(town.seen))
