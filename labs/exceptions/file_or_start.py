try:
    with open("visits.txt", encoding="utf-8") as file:
        visits = int(file.read())
except FileNotFoundError:
    print("No file yet, so the count starts at 0.")
    visits = 0

visits += 1
with open("visits.txt", "w", encoding="utf-8") as file:
    file.write(f"{visits}\n")
print("Visits:", visits)
