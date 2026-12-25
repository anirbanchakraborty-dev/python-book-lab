halves = []
for number in [4, 7, 10, 13]:
    if number % 2 == 0:
        halves.append(number // 2)
print(halves)

codes = {}
for letter in "abc":
    codes[letter] = ord(letter)
print(codes)
