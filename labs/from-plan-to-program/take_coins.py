# Write down 0 as paid.
paid = 0
price = 130

# Repeat as long as paid is less than the price:
while paid < price:
    # Wait for the customer.
    answer = input("Coin, or cancel: ")
    # Take the coin and add it to paid.
    paid = paid + int(answer)
    print("paid", paid)

# If the customer presses cancel, hand back every coin taken and stop.
# Let any other coin fall through to the tray.
# Drop the drink.
# Write down paid minus the price as the change.
# Give the change.
