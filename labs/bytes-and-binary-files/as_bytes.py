with open("sunset.bmp", "rb") as file:
    data = file.read()

print(len(data), "bytes")
print(data[:14])
print("First dot:", list(data[54:57]))
