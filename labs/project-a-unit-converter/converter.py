KM_IN_A_MILE = 1.609344
KG_IN_A_POUND = 0.45359237

km = float(input("Distance in km: "))
kg = float(input("Weight in kg: "))
celsius = float(input("Temperature in degrees Celsius: "))

miles = km / KM_IN_A_MILE
pounds = kg / KG_IN_A_POUND
fahrenheit = celsius * 9 / 5 + 32

print()
print(f"{'Distance':<14}{km:>8.1f} km {miles:>8.1f} miles")
print(f"{'Weight':<14}{kg:>8.1f} kg {pounds:>8.1f} pounds")
print(f"{'Temperature':<14}{celsius:>8.1f} C  {fahrenheit:>8.1f} F")
