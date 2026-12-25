wanted = input("Search for: ")
found = 0

with open("house.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        if wanted in line:
            found += 1
            print(f"line {number}: {line.strip()}")

print(f"Lines found: {found}")
