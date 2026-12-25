"""Counts how many names want a box that another name wanted before."""

from hash_table import text_hash

NAMES = "Anna Ben Dan Eva Finn Gus Hugo Ida Jon Kim Leo Maya Nina Omar Rosa Sam"


def add_letters(text):
    """A weaker hash, which only adds the numbers of the letters."""
    return sum(ord(letter) for letter in text)


def collisions(names, make_hash, size):
    """Return how many names find their own box already wanted."""
    wanted = set()
    count = 0
    for name in names:
        box = make_hash(name) % size
        if box in wanted:
            count = count + 1
        wanted.add(box)
    return count


names = NAMES.split()
print(len(names), "names")
for size in [16, 32, 64, 128]:
    print(f"{size:>4} boxes: {collisions(names, text_hash, size)} collisions")

swapped = ["Amy", "May", "Yam", "Mya", "Leo", "Loe", "Ole"]
print("same letters, 128 boxes")
lowered = [name.lower() for name in swapped]
print("  text_hash:  ", collisions(lowered, text_hash, 128))
print("  add_letters:", collisions(lowered, add_letters, 128))
