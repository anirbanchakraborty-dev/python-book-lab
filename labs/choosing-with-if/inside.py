age = int(input("Age: "))

if age < 18:
    adult = input("Is an adult with you? ")
    if adult == "yes":
        print("Come in.")
    else:
        print("Come back with an adult.")
else:
    print("Come in.")
