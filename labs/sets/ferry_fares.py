fares = {
    frozenset({"Quay", "Island"}): 9,
    frozenset({"Island", "Lighthouse"}): 6,
}

print(fares[frozenset({"Quay", "Island"})])
print(fares[frozenset({"Island", "Quay"})])
