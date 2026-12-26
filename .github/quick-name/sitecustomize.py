"""Answer the name of this computer at once, on GitHub's Macs only.

Python's web server asks for the computer's full name when it starts. GitHub's
Macs take about 35 seconds to answer, so the tests put this folder on PYTHONPATH.
"""

import socket

ask = socket.getfqdn


def getfqdn(name=""):
    """Return localhost for this computer, and ask the system for any other."""
    return "localhost" if name in ("127.0.0.1", "::1") else ask(name)


socket.getfqdn = getfqdn
