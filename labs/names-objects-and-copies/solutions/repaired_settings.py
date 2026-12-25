import copy

standard = {"volume": 5, "alarms": ["7:00"]}
mine = copy.deepcopy(standard)
mine["volume"] = 9
mine["alarms"].append("7:10")
print("standard:", standard)
print("mine:    ", mine)
