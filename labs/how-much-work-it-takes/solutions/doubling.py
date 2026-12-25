"""Shows what happens to each count when the list becomes twice as long."""

for names in [1000, 2000]:
    halvings = 0
    left = names
    while left > 0:
        halvings = halvings + 1
        left = left // 2
    print(names, "names:", names, "or", halvings, "or", names * (names - 1) // 2)
