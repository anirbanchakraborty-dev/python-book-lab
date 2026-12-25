with open("two_lines.txt", "wb") as file:
    file.write(b"one\r\ntwo\r\n")

with open("two_lines.txt", "rb") as file:
    print("As bytes:", file.read())

with open("two_lines.txt", encoding="utf-8") as file:
    print("As text: ", repr(file.read()))
