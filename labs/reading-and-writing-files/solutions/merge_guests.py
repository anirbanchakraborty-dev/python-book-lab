def lines_of(name):
    """Return the lines of a text file as a list, without line ends."""
    with open(name, encoding="utf-8") as file:
        return [line.strip() for line in file]


guests = sorted(set(lines_of("friends.txt")) | set(lines_of("family.txt")))

with open("guests.txt", "w", encoding="utf-8") as file:
    for guest in guests:
        file.write(guest + "\n")

print(f"{len(guests)} guests: {', '.join(lines_of('guests.txt'))}")
