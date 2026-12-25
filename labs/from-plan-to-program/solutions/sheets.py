answer = input("Photographs: ")
while not answer.isdecimal():
    print("Please type a whole number, such as 9.")
    answer = input("Photographs: ")

photos = int(answer)
sheets = photos // 8
if photos % 8 > 0:
    sheets = sheets + 1

print("Sheets:", sheets)
