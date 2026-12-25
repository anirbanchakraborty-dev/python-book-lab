distance = float(input("Distance in km: "))
used = float(input("Liters per 100 km: "))
price = float(input("Price of a liter: "))

liters = distance / 100 * used
print(f"Fuel: {liters:.1f} liters")
print(f"Cost: {liters * price:.2f}")
