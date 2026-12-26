"""Recognizes a picture by its first bytes, with an old module."""

import imghdr


def is_png(path):
    """Return True if the file begins as a PNG picture does."""
    return imghdr.what(path) == "png"
