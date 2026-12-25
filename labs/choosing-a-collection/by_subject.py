lessons = [
    ("Mon", 9, "Math"), ("Mon", 10, "Art"), ("Mon", 11, "Music"),
    ("Tue", 9, "History"), ("Tue", 10, "Math"), ("Tue", 11, "Science"),
    ("Wed", 9, "Science"), ("Wed", 10, "Music"), ("Wed", 11, "Math"),
    ("Thu", 9, "Art"), ("Thu", 10, "History"),
]  # fmt: skip

times = {}
for day, hour, subject in lessons:
    if subject not in times:
        times[subject] = []
    times[subject].append((day, hour))

for subject, when in times.items():
    print(subject, when)
print("Art:", times["Art"])
