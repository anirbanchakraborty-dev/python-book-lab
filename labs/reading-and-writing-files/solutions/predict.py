with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("one")
    file.write("two\n")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("three\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.readline().strip())
    print(file.read().strip())
