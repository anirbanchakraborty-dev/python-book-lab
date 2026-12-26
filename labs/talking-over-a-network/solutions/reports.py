"""Sends three reports and reads the server's complaint about each bad one."""

import json
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.append(str(Path(__file__).resolve().parent.parent))

from town_server import running  # noqa: E402


def send(address, body):
    """Send some bytes and return the status code and the server's answer."""
    headers = {"Content-Type": "application/json"}
    request = Request(f"{address}/reports", data=body, headers=headers)
    try:
        with urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except HTTPError as error:
        with error:
            return error.code, json.load(error)


with running() as town:
    for body in [
        json.dumps({"town": "Kochi", "degrees": 30}).encode("utf-8"),
        json.dumps({"town": "Atlantis", "degrees": 9}).encode("utf-8"),
        b"it is warm in Kochi",
    ]:
        print(body, *send(town.address, body))
    print("reports kept:", len(town.reports))
