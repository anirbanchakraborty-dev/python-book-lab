visitors = ["Spain", "Japan", "Spain", "Brazil", "Japan", "Spain"]
countries = set(visitors)

print(len(visitors), "visitors")
print(len(countries), "countries")
print(sorted(countries))
print(countries == {"Brazil", "Japan", "Spain"})
