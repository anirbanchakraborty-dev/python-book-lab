word = "café"
data = word.encode("utf-8")
print(data)
print(len(word), "characters,", len(data), "bytes")
print(data.decode("utf-8"))
print(word.encode("cp1252"))
print(len("tea €".encode("utf-8")))
