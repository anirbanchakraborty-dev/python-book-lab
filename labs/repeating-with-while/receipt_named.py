total = 0

while (answer := input("Price, or Enter to finish: ")) != "":
    total += float(answer)

print(f"{total:.2f} in total")
