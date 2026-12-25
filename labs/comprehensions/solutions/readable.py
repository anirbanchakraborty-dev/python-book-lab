trips = [("Oslo", [2, 9]), ("Rome", [5, 1, 7]), ("Lima", [])]

long_stays = []
for city, nights in trips:
    for stay in nights:
        if stay >= 5:
            long_stays.append((city, stay))

print(long_stays)
print([(city, stay) for city, nights in trips for stay in nights if stay >= 5])
