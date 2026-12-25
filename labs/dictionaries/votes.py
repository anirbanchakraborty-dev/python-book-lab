votes = ["pizza", "salad", "pizza", "soup", "salad", "pizza"]

counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1
    print(f"{vote:<6}", counts)
