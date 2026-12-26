"""Prints every part of a reply."""

from urllib.request import urlopen

from town_server import running

with running() as town:
    with urlopen(f"{town.address}/", timeout=5) as reply:
        body = reply.read()
        print("status: ", reply.status, reply.reason)
        for name, value in reply.headers.items():
            print("header: ", f"{name}: {value}")
print("body:   ", body)
print("as text:", repr(body.decode("utf-8")))
