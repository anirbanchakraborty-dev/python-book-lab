a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c

print("The largest is", largest)
