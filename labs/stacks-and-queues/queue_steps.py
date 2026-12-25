"""Shows a line of customers after each change."""

from linked_queue import LinkedQueue

line = LinkedQueue()
print("nobody       ", line)
for name in ["Anna", "Omar", "Leo"]:
    line.join(name)
    print(f"{name} joins".ljust(13), line)
print(f"{line.leave()} leaves".ljust(13), line)
line.join("Maya")
print("Maya joins".ljust(13), line)
while line:
    print(f"{line.leave()} leaves".ljust(13), line)
try:
    line.leave()
except IndexError as error:
    print("Refused:", error)
