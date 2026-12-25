with open("recipe.txt", encoding="utf-8") as file:
    for line in file:
        print(line)

print("Again, without the line ends:")
with open("recipe.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
