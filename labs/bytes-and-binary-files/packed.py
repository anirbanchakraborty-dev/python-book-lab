import struct

record = struct.pack("<Hhf", 1000, -5, 21.5)
print(record.hex(" "))
print(len(record), struct.calcsize("<Hhf"))

number, change, warmth = struct.unpack("<Hhf", record)
print(number, change, warmth)

for size, letter in [("one byte", "B"), ("two bytes", "H"), ("four bytes", "I")]:
    print(size, struct.pack("<" + letter, 200).hex(" "))
