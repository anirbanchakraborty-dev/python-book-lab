mark = int(input("Mark, 0 to 100: "))

if mark < 0 or mark > 100:
    print("A mark is from 0 to 100.")
elif mark >= 90:
    print("A")
elif mark >= 80:
    print("B")
elif mark >= 70:
    print("C")
elif mark >= 60:
    print("D")
else:
    print("F")
