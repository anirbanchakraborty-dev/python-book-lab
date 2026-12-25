items = ["bread", "apples", "rice"]

with open("shopping.txt", "w", encoding="utf-8") as file:
    for item in items:
        file.write(item + "\n")

with open("shopping.txt", encoding="utf-8") as file:
    text = file.read()

print(text)
