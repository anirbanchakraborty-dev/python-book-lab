with (
    open("recipe.txt", encoding="utf-8") as source,
    open("numbered.txt", "w", encoding="utf-8") as target,
):
    for number, line in enumerate(source, start=1):
        target.write(f"{number:>3}  {line}")

with open("numbered.txt", encoding="utf-8") as file:
    print(file.read(), end="")
