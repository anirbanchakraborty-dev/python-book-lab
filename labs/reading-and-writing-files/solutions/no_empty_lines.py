with open("poem.txt", encoding="utf-8") as file:
    lines = [line for line in file if line.strip() != ""]

with open("poem.txt", "w", encoding="utf-8") as file:
    for line in lines:
        file.write(line)

with open("poem.txt", encoding="utf-8") as file:
    print(file.read(), end="")
