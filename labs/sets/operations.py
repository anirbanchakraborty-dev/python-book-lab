morning = {"bus", "tram", "ferry"}
night = {"bus", "taxi"}

print("either:      ", sorted(morning | night))
print("both:        ", sorted(morning & night))
print("morning only:", sorted(morning - night))
print("night only:  ", sorted(night - morning))
print("just one:    ", sorted(morning ^ night))
print({"bus"} <= morning, night <= morning)
