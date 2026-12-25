lessons = [
    ("Mon", 9, "Math"), ("Mon", 10, "Art"), ("Mon", 11, "Music"),
    ("Tue", 9, "History"), ("Tue", 10, "Math"), ("Tue", 11, "Science"),
    ("Wed", 9, "Science"), ("Wed", 10, "Music"), ("Wed", 11, "Math"),
    ("Thu", 9, "Art"), ("Thu", 10, "History"),
]  # fmt: skip
by_time = {(day, hour): subject for day, hour, subject in lessons}


def find_in_list(wanted_day, wanted_hour):
    """Return the lesson at a time, or "free", and the steps taken."""
    steps = 0
    for day, hour, subject in lessons:
        steps += 1
        if day == wanted_day and hour == wanted_hour:
            return subject, steps
    return "free", steps


def times_in_list(wanted):
    """Return the times of a subject, and the steps taken."""
    steps = 0
    times = []
    for day, hour, subject in lessons:
        steps += 1
        if subject == wanted:
            times.append((day, hour))
    return times, steps


def times_in_dictionary(wanted):
    """Return the times of a subject, and the steps taken."""
    steps = 0
    times = []
    for time, subject in by_time.items():
        steps += 1
        if subject == wanted:
            times.append(time)
    return times, steps


print("What is on Wed at 11?")
print("  list:      ", find_in_list("Wed", 11))
print("  dictionary:", (by_time.get(("Wed", 11), "free"), 1))
print("Is Thu at 11 free?")
print("  list:      ", find_in_list("Thu", 11))
print("  dictionary:", (by_time.get(("Thu", 11), "free"), 1))
print("When is Art?")
print("  list:      ", times_in_list("Art"))
print("  dictionary:", times_in_dictionary("Art"))
