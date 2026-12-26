"""The second stage: a program adds books by form and by JSON, and reads the log."""

import json
import logging
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from trying import running

logging.basicConfig(
    stream=sys.stdout, level=logging.INFO, format="    log: %(levelname)s %(message)s"
)

FORM = urlencode({"title": "Bread & Salt", "author": "Leo Marsh"}).encode("ascii")
MESSAGE = json.dumps({"title": "The Harbor", "author": "Mei Lin"}).encode("utf-8")

with running(Path("visit.db")) as address:
    print("a form")
    with urlopen(f"{address}/books", data=FORM, timeout=5) as reply:
        print("the browser ends at", reply.url.removeprefix(address), reply.status)

    kind = {"Content-Type": "application/json"}
    for title in ["JSON", "the same JSON again"]:
        print(title)
        request = Request(f"{address}/books.json", data=MESSAGE, headers=kind)
        try:
            with urlopen(request, timeout=5) as reply:
                print(reply.status, json.load(reply))
        except HTTPError as error:
            with error:
                print(error.code, json.load(error))

    print("the first book is read")
    with urlopen(f"{address}/books/1/read", data=b"", timeout=5) as reply:
        print(reply.read().decode("utf-8"))
