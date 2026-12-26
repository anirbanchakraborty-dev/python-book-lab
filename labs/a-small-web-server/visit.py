"""Visits a server of this chapter and prints every request and reply.

Usage: python3 visit.py FILE VISIT ...

A visit is a path, such as /bread, or a path, a space and the form that is sent
to it, such as "/notes note=tea". The server runs on a free port of this
computer for as long as the visits last.
"""

import http.client
import importlib
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

HERE = "127.0.0.1"
SHOWN = ["Location", "Allow", "Content-Type"]


def find_handler(file):
    """Import a program and return the handler class that it defines."""
    path = Path(file)
    sys.path.append(str(path.resolve().parent))
    module = importlib.import_module(path.stem)
    for value in vars(module).values():
        if (
            isinstance(value, type)
            and issubclass(value, BaseHTTPRequestHandler)
            and value.__module__ == module.__name__
        ):
            return value
    raise SystemExit(f"{file} has no handler")


def visit(port, words):
    """Send one request and print what comes back."""
    path, space, form = words.partition(" ")
    method = "POST" if space else "GET"
    kind = "application/x-www-form-urlencoded"
    if form.startswith(("{", "[", '"')):
        kind = "application/json"
    print(">", method, words)
    connection = http.client.HTTPConnection(HERE, port, timeout=5)
    try:
        connection.request(
            method,
            path,
            body=form.encode("utf-8") if space else None,
            headers={"Content-Type": kind} if space else {},
        )
        reply = connection.getresponse()
        print("<", reply.status, reply.reason)
        for name in SHOWN:
            if name in reply.headers:
                print("<", f"{name}: {reply.headers[name]}")
        if text := reply.read().decode("utf-8").rstrip():
            print(text)
    finally:
        connection.close()


def main(arguments):
    """Start the server, make the visits, and stop it."""
    handler = find_handler(arguments[0])
    handler.log_message = lambda self, format, *args: None  # visit prints instead
    server = ThreadingHTTPServer((HERE, 0), handler)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        for words in arguments[1:]:
            visit(server.server_address[1], words)
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


if __name__ == "__main__":
    main(sys.argv[1:])
