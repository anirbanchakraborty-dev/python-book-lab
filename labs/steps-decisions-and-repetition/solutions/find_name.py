"""Looks for a name on a list, from the top."""

names = ["Mira", "Ben", "Hana", "Ivan"]

for wanted in ["Hana", "Ivan", "Zoe"]:
    answer = "not on the list"
    looked_at = 0
    while answer == "not on the list" and looked_at < len(names):
        name = names[looked_at]
        looked_at = looked_at + 1
        if name == wanted:
            answer = "on the list"
    print(wanted, "is", answer, "after", looked_at, "names")
