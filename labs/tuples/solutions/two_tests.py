names = ["Ada", "Bo", "Chen", "Dina"]
first_test = [61, 74, 80, 55]
second_test = [70, 71, 88, 55]

for name, first, second in zip(names, first_test, second_test):
    print(f"{name:<6}{first:>4}{second:>4}{second - first:>4}")
