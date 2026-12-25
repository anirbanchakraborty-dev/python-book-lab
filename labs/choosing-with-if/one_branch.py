total = float(input("Order total: "))
delivery = 4.5

if total >= 50:
    delivery = 0
    print("Delivery is free.")

print(f"To pay: {total + delivery:.2f}")
