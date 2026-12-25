weight = float(input("Weight in kg: "))

if weight <= 0:
    print("A parcel weighs more than 0 kg.")
elif weight <= 2:
    print("The parcel costs 5.")
elif weight <= 10:
    print("The parcel costs 9.")
else:
    print("The parcel is too heavy.")
