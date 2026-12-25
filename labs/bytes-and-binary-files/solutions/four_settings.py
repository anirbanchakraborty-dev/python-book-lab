def pack(sound, hints, level, color):
    """Put two switches, a level 0 to 7 and a color 0 to 7 into one byte."""
    return sound << 7 | hints << 6 | level << 3 | color


def unpack(byte):
    """Return the four settings that pack() put into a byte."""
    return byte >> 7, byte >> 6 & 1, byte >> 3 & 0b111, byte & 0b111


byte = pack(sound=1, hints=0, level=5, color=2)
print(f"{byte:08b} is {byte}")
print(unpack(byte))
print(unpack(pack(0, 1, 7, 7)))
