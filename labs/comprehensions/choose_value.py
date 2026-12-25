delays = [0, 12, 3, 0, 25, 7]

words = ["late" if minutes > 5 else "on time" for minutes in delays]
print(words)
