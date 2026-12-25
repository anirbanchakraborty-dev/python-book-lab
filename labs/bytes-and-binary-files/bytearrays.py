data = bytearray(b"Hi!")
data[0] = 104
data.append(33)
print(data)
data.extend(b" Bye")
print(bytes(data))
