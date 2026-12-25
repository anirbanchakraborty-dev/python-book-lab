import struct


def picture_size(name):
    """Return the width and height of a BMP picture, or None for another file."""
    with open(name, "rb") as file:
        header = file.read(26)
    if len(header) < 26 or header[:2] != b"BM":
        return None
    return struct.unpack("<ii", header[18:26])


print(picture_size("sunset.bmp"))
print(picture_size("plain.txt"))
