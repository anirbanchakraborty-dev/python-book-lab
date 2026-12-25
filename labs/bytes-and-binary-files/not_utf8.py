data = "café".encode("cp1252")
print(data)

try:
    data.decode("utf-8")
except UnicodeDecodeError as error:
    print(error)

print(data.decode("cp1252"))
print(data.decode("utf-8", errors="replace"))
