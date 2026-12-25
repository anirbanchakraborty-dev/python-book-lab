films = [
    ("Dune", 2021),
    ("Alien", 1979),
    ("Coco", 2017),
    ("Up", 2009),
    ("Arrival", 2016),
]

films.sort(key=lambda film: film[0])
print([title for title, year in films])

# The names stay in order inside each decade.
films.sort(key=lambda film: film[1] // 10, reverse=True)
print([title for title, year in films])
