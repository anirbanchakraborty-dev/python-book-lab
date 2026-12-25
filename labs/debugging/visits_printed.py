def count_visits(lines: list[str]) -> dict[str, int]:
    """Count the visits of each person."""
    visits = {}
    for line in lines:
        name = line.strip()
        print("name is", name)
        if not name:
            print("EMPTY LINE!!!")
            continue
        visits[name] = visits.get(name, 0) + 1
    print("finished", len(visits))
    return visits


print(count_visits(["Anna", " Omar", "", "Anna"]))
