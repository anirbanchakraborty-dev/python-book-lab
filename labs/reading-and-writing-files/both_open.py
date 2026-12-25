with (
    open("recipe.txt", encoding="utf-8") as source,
    open("loud.txt", "w", encoding="utf-8") as target,
):
    for line in source:
        target.write(line.upper())

with open("loud.txt", encoding="utf-8") as file:
    print(file.read(), end="")
