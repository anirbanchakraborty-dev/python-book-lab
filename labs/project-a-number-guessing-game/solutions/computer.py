print("Think of a number from 1 to 100.")
low = 1
high = 100
tries = 0
answer = ""

while answer != "right" and low <= high:
    guess = (low + high) // 2
    answer = input(f"Is it {guess}? low, high or right: ")
    if answer == "low":
        low = guess + 1
        tries += 1
    elif answer == "high":
        high = guess - 1
        tries += 1
    elif answer == "right":
        tries += 1
    else:
        print("Please answer low, high or right.")

if answer == "right":
    print(f"Found. Tries: {tries}")
else:
    print("No number fits those answers.")
