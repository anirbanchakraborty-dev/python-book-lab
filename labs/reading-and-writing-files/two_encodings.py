with open("menu.txt", "w", encoding="utf-8") as file:
    file.write("Café crème: 3 €\n")

with open("menu.txt", encoding="utf-8") as file:
    print("Read as utf-8: ", file.read(), end="")

with open("menu.txt", encoding="cp1252") as file:
    print("Read as cp1252:", file.read(), end="")
