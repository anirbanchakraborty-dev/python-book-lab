week_one = [["swim", "piano"], ["chess"]]
week_two = week_one.copy()

week_two.append(["rest"])
week_two[0].append("judo")
print("Week one:", week_one)
print("Week two:", week_two)
print(week_one is week_two, week_one[0] is week_two[0])
