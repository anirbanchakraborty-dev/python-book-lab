# Readings from the water meter, in liters.
yesterday = 4182
today = 4195

used = today - yesterday  # today's reading is never the smaller one
print("Water used:", used)
