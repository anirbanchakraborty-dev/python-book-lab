"""Follows the number in each repetition of the exercise for a few rounds."""

number = 20
seen = [number]
while number > 0 and len(seen) < 8:
    number = number - 6
    seen.append(number)
print("take away 6 as long as it is more than 0:", seen)

number = 20
seen = [number]
while number != 0 and len(seen) < 8:
    number = number - 6
    seen.append(number)
print("take away 6 until it is 0:", seen)

number = 1
seen = [number]
while number <= 20 and len(seen) < 8:
    number = number * 2
    seen.append(number)
print("double until it is more than 20:", seen)
