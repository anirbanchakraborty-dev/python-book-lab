KM_IN_A_MILE = 1.609344
LITERS_IN_A_GALLON = 3.785411784  # the gallon used in the United States

used = float(input("Liters per 100 km: "))
miles = 100 / KM_IN_A_MILE
gallons = used / LITERS_IN_A_GALLON
print(f"{miles / gallons:.1f} miles per gallon")
