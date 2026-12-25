most = 0

for number in range(1, 1001):
    low = 1
    high = 1000
    tries = 0
    guess = 0
    while guess != number:
        guess = (low + high) // 2
        tries += 1
        if guess < number:
            low = guess + 1
        elif guess > number:
            high = guess - 1
    if tries > most:
        most = tries

print("The most guesses needed:", most)
