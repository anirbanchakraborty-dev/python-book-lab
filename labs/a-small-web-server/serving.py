"""Starts a server for this computer alone and stops it with Ctrl+C."""

import sys
from http.server import ThreadingHTTPServer

HERE = "127.0.0.1"  # this computer, so no other one can connect


def serve(handler, port=8000):
    """Answer requests until Ctrl+C. Another port may follow the file's name."""
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    try:
        server = ThreadingHTTPServer((HERE, port), handler)
    except OSError as error:
        sys.exit(f"The server cannot use port {port}: {error.strerror}.")
    with server:
        print(f"Open http://{HERE}:{server.server_address[1]}/ in a browser.")
        print("Press Ctrl+C to stop the server.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
