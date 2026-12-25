import struct

with open("sunset.bmp", "rb") as file:
    header = file.read(14)

print(header.hex(" "))
mark, total, unused, start = struct.unpack("<2sIII", header)
print(mark, total, start)
