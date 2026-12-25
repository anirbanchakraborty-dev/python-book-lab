"""Does by hand what a for loop does with a list."""

shopping = ["tea", "milk", "bread"]

print("With for")
for item in shopping:
    print(" ", item)

print("By hand")
place = iter(shopping)
print("  iter() gives a", type(place).__name__)
while True:
    try:
        item = next(place)
    except StopIteration:
        print("  next() raises StopIteration, so the loop ends")
        break
    print("  next() gives", item)

print("Two iterators keep two places")
first = iter(shopping)
second = iter(shopping)
print(" ", next(first), next(first), next(second))
