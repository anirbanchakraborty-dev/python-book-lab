shopping = []

while True:
    words = input("> ").lower().split()
    if words == ["done"]:
        break
    elif words == ["show"]:
        print(", ".join(shopping))
    elif len(words) == 2 and words[0] == "add":
        shopping.append(words[1])
    elif len(words) == 2 and words[0] == "remove":
        if words[1] in shopping:
            shopping.remove(words[1])
        else:
            print(words[1], "is not on the list.")
    else:
        print("Type add or remove and one word, or show, or done.")

print("To buy:", len(shopping))
for thing in shopping:
    print("-", thing)
