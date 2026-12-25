def print_rule():
    """Print a line of twenty dashes."""
    print("-" * 20)


print_rule()
print(f"{'Corner Shop':^20}")
print_rule()
print(f"{'Apples':<12}{2.40:>8.2f}")
print(f"{'Bread':<12}{3.10:>8.2f}")
print_rule()
print(f"{'Total':<12}{2.40 + 3.10:>8.2f}")
print_rule()
