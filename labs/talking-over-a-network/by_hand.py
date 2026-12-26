"""Sends a request without urllib, as plain text over a connection."""

import socket

from town_server import running

with running() as town:
    host, port = town.server_address
    request = (
        "GET /weather?town=Oslo HTTP/1.1\r\n"
        f"Host: {host}:{port}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )
    with socket.create_connection((host, port), timeout=5) as connection:
        connection.sendall(request.encode("ascii"))
        reply = b""
        while piece := connection.recv(1024):  # an empty piece means the end
            reply += piece

print("sent:    ", request.splitlines()[0])
head, _, body = reply.partition(b"\r\n\r\n")
for line in head.decode("ascii").split("\r\n"):
    print("received:", line)
print("received: an empty line")
print("received:", body.decode("utf-8"))
