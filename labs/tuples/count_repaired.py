tag = ("lamp", 35, "blue")
name, price, color = tag
print(name, price, color)

name, *details = tag
print(name, details)
