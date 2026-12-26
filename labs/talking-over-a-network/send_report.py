"""Sends JSON to the server and reads what it says back."""

import json
from urllib.request import Request, urlopen

from town_server import running

report = {"town": "Oslo", "degrees": 3}
body = json.dumps(report).encode("utf-8")

with running() as town:
    request = Request(
        f"{town.address}/reports",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=5) as reply:
        print(request.method, body)
        print(reply.status, reply.reason, json.load(reply))
    print("the server has:", town.reports)
