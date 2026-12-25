import sys

print(sys.argv)
print("The program is", sys.argv[0])
for number, word in enumerate(sys.argv[1:], start=1):
    print(f"Argument {number} is {word}")
