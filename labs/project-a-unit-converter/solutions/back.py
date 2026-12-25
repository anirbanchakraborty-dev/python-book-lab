KM_IN_A_MILE = 1.609344
KG_IN_A_POUND = 0.45359237

miles = float(input("Distance in miles: "))
pounds = float(input("Weight in pounds: "))
fahrenheit = float(input("Temperature in degrees Fahrenheit: "))

km = miles * KM_IN_A_MILE
kg = pounds * KG_IN_A_POUND
celsius = (fahrenheit - 32) * 5 / 9

print()
print(f"{'Distance':<14}{miles:>8.1f} miles  {km:>8.1f} km")
print(f"{'Weight':<14}{pounds:>8.1f} pounds {kg:>8.1f} kg")
print(f"{'Temperature':<14}{fahrenheit:>8.1f} F      {celsius:>8.1f} C")
