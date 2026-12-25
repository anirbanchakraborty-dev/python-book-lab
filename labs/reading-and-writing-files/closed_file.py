with open("recipe.txt", encoding="utf-8") as file:
    title = file.readline().strip()

print(title)
print(file.readline())
