data = "café".encode("latin-1")
print(data)

try:
    data.decode("utf-8")
except UnicodeDecodeError as error:
    print(error)

print(data.decode("latin-1"))
print(data.decode("utf-8", errors="replace"))
