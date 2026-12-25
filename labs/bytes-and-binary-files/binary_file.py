with open("counts.bin", "wb") as file:
    file.write(bytes([3, 0, 250]))

with open("counts.bin", "ab") as file:
    file.write(b"end")

with open("counts.bin", "rb") as file:
    print(file.read(2))
    print(file.read())
    print(file.read())
