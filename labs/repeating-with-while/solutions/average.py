total = 0
count = 0

while (answer := input("Temperature, or Enter to finish: ")) != "":
    total += float(answer)
    count += 1

if count == 0:
    print("No temperatures were given.")
else:
    print(f"The average is {total / count:.1f}")
