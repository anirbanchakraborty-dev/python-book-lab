total = 0
count = 0

while True:
    answer = input("Price, or Enter to finish: ")
    if answer == "":
        break
    total += float(answer)
    count += 1

print(f"{count} prices, {total:.2f} in total")
