monday = ["swim", "piano"]
tuesday = monday.copy()
friday = monday[:]
sunday = list(monday)

tuesday.append("chess")
print("Monday: ", monday)
print("Tuesday:", tuesday)
print(friday is monday, sunday is monday)
