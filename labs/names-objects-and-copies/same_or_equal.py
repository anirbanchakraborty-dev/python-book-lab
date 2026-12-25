monday = ["swim", "piano"]
tuesday = monday
friday = ["swim", "piano"]

print(monday == tuesday, monday is tuesday)
print(monday == friday, monday is friday)
print(id(monday) == id(tuesday), id(monday) == id(friday))

friday.append("chess")
print(monday == friday)
