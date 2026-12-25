KINDS = {
    b"\x89PNG\r\n\x1a\n": "PNG picture",
    b"GIF8": "GIF picture",
    b"BM": "BMP picture",
    b"%PDF-": "PDF document",
    b"PK\x03\x04": "ZIP archive",
}


def kind_of(beginning):
    """Return the kind of file that starts with these bytes."""
    for mark, kind in KINDS.items():
        if beginning.startswith(mark):
            return kind
    return "unknown"


for name in ["sunset.bmp", "plain.txt"]:
    with open(name, "rb") as file:
        print(f"{name:<12}{kind_of(file.read(16))}")

for beginning in [b"%PDF-1.7\n", b"\x89PNG\r\n\x1a\n\x00\x00", b"PK\x03"]:
    print(beginning, kind_of(beginning))
