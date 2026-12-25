number = "5555000011112222"
hidden = "*" * (len(number) - 4)
print(hidden + number[-4:])
