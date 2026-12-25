shelves = {"top": ["jam", "rice", "tea"], "low": ["oil", "salt", "nuts"]}

short = []
for shelf, things in shelves.items():
    if shelf == "low":
        continue
    for thing in things:
        if len(thing) < 4:
            short.append(thing)

print(short)
