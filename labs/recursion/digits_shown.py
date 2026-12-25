def digit_sum(number, indent=""):
    """Return the sum of the digits, saying when each call starts and ends."""
    print(f"{indent}enter: number {number}")
    if number < 10:
        result = number
    else:
        result = number % 10 + digit_sum(number // 10, indent + "    ")
    print(f"{indent}leave: returns {result}")
    return result


print(digit_sum(4073))
