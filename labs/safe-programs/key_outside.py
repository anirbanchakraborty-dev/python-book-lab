"""Reads a secret key from the environment, and never prints it."""

import os

NAME = "READING_LIST_KEY"


def read_key(settings):
    """Return the key from the settings, or stop with a clear message."""
    key = settings.get(NAME, "")
    if not key:
        raise SystemExit(f"set {NAME} before starting this program")
    if len(key) < 32:
        raise SystemExit(f"{NAME} is too short, it needs 32 characters")
    return key


made_up = {NAME: "only-an-example-for-this-listing-0000"}
key = read_key(made_up)
print(f"with a made-up environment: a key of {len(key)} characters")

print("with the real environment:")
read_key(os.environ)
