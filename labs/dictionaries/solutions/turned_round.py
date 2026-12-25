capitals = {"Kenya": "Nairobi", "Peru": "Lima", "Japan": "Tokyo"}

countries = {}
for country, capital in capitals.items():
    countries[capital] = country

print(countries)
print(countries["Lima"])
