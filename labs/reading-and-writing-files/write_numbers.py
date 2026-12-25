steps = [4200, 8100, 5600]

with open("steps.txt", "w", encoding="utf-8") as file:
    for count in steps:
        file.write(f"{count}\n")

with open("steps.txt", encoding="utf-8") as file:
    again = [int(line) for line in file]

print(again)
print(again == steps)
