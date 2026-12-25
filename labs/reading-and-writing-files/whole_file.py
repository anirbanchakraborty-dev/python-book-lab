with open("recipe.txt", encoding="utf-8") as file:
    text = file.read()

print(text)
print(type(text))
print(len(text), "characters")
print("eggs" in text)
