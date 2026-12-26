with open("menu.txt", "w", encoding="utf-8") as file:
    file.write("Café crème: 3 £\n")

with open("menu.txt", encoding="utf-8") as file:
    print("Read as utf-8:  ", file.read(), end="")

with open("menu.txt", encoding="latin-1") as file:
    print("Read as latin-1:", file.read(), end="")
