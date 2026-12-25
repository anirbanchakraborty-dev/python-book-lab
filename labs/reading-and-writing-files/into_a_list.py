with open("recipe.txt", encoding="utf-8") as file:
    raw = [line for line in file]
print(raw)

with open("recipe.txt", encoding="utf-8") as file:
    lines = [line.strip() for line in file]
print(lines)
print(f"{lines[0]} needs {len(lines) - 1} things.")
