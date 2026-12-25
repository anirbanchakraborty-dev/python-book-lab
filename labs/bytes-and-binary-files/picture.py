WIDTH = 64
HEIGHT = 48


def number(value, size):
    """Return a whole number as bytes, with the smallest part first."""
    return value.to_bytes(size, "little")


row_size = WIDTH * 3
start = 14 + 40
total = start + row_size * HEIGHT

with open("sunset.bmp", "wb") as file:
    file.write(b"BM" + number(total, 4) + number(0, 4) + number(start, 4))
    file.write(number(40, 4) + number(WIDTH, 4) + number(HEIGHT, 4))
    file.write(number(1, 2) + number(24, 2) + number(0, 24))
    for row in range(HEIGHT):
        for column in range(WIDTH):
            red = 255 - row * 2
            green = 60 + row * 3
            blue = 30 + row * 4
            file.write(bytes([blue, green, red]))

print(f"sunset.bmp: {WIDTH} by {HEIGHT} dots, {total} bytes")
