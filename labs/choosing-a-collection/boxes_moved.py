def insert_by_hand(row, place, value):
    """Insert a value into a list, and return how many values moved along."""
    moved = 0
    row.append(value)
    for position in range(len(row) - 1, place, -1):
        row[position] = row[position - 1]
        moved += 1
    row[place] = value
    return moved


for length in [5, 1000]:
    front = list(range(length))
    end = list(range(length))
    print(length, "values")
    print("  insert at the front moves", insert_by_hand(front, 0, 99))
    print("  insert at the end moves", insert_by_hand(end, length, 99))

row = [10, 20, 30, 40]
insert_by_hand(row, 1, 15)
print(row)
