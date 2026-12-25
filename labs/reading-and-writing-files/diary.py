note = input("Today: ")

with open("diary.txt", "a", encoding="utf-8") as file:
    file.write(note + "\n")

print("The diary so far:")
with open("diary.txt", encoding="utf-8") as file:
    for line in file:
        print("-", line.strip())
