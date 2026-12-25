shelves = {"top": ["jam", "rice", "tea"], "low": ["oil", "salt", "nuts"]}

short = [t for s, ts in shelves.items() if s != "low" for t in ts if len(t) < 4]
print(short)
