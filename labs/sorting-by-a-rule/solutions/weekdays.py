ORDER = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
PLACE = {day: place for place, day in enumerate(ORDER)}

chores = [("Sat", "shop"), ("Mon", "bins"), ("Thu", "plants"), ("Mon", "post")]
print(sorted(chores, key=lambda chore: PLACE[chore[0]]))
