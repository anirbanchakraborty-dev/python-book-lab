with open("scores.txt", encoding="utf-8") as file:
    lines = [line.strip() for line in file]

print(f"{len(lines)} in the file: {', '.join(lines)}")
