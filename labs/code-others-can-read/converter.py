KM_IN_A_MILE = 1.609344
KG_IN_A_POUND = 0.45359237

print("1  Distance, km to miles")
print("2  Weight, kg to pounds")
print("3  Temperature, Celsius to Fahrenheit")
choice = input("Choice: ").strip()

if choice == "1":
    km = float(input("Distance in km: "))
    print(f"{km:.1f} km is {km / KM_IN_A_MILE:.1f} miles")
elif choice == "2":
    kg = float(input("Weight in kg: "))
    print(f"{kg:.1f} kg is {kg / KG_IN_A_POUND:.1f} pounds")
elif choice == "3":
    celsius = float(input("Temperature in degrees Celsius: "))
    print(f"{celsius:.1f} C is {celsius * 9 / 5 + 32:.1f} F")
else:
    print("Please choose 1, 2 or 3.")
