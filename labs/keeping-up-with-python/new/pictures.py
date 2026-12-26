"""Recognizes a picture by its first bytes."""

PNG_START = b"\x89PNG\r\n\x1a\n"


def is_png(path):
    """Return True if the file begins as a PNG picture does."""
    with open(path, "rb") as file:
        return file.read(len(PNG_START)) == PNG_START
