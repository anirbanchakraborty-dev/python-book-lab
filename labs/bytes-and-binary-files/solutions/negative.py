with open("sunset.bmp", "rb") as file:
    data = bytearray(file.read())

print("First dot before:", list(data[54:57]))
for place in range(54, len(data)):
    data[place] = 255 - data[place]
print("First dot after: ", list(data[54:57]))

with open("negative.bmp", "wb") as file:
    file.write(data)
