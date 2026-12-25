number = 1000
little = number.to_bytes(2, "little")
big = number.to_bytes(2, "big")
print(list(little), list(big))
print(little[0] + little[1] * 256)
print(int.from_bytes(little, "little"), int.from_bytes(big, "big"))
print(int.from_bytes(little, "big"))
