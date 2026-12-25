"""Finds keys in the table of eight boxes and counts the boxes looked into."""

from hash_table import HashTable

rooms = HashTable()
for name, room in [("Leo", 12), ("Omar", 7), ("Rosa", 31), ("Ida", 20), ("Anna", 4)]:
    rooms.put(name, room)
print(rooms)

for name in ["Leo", "Ida", "Anna", "Eva", "Ben", "Kim", "Lena"]:
    rooms.looks = 0
    try:
        answer = f"room {rooms.get(name)}"
    except KeyError:
        answer = "not here"
    print(f"{name:5} {answer:9} boxes looked into: {rooms.looks}")

rooms.put("Leo", 15)
print("Leo moves to room", rooms.get("Leo"), "and there are still", len(rooms))
for name in ["Tom", "Hugo", "Lena"]:
    rooms.put(name, 1)
print(rooms)
try:
    rooms.put("Ben", 9)
except OverflowError as error:
    print("Ben refused:", error)
