def ask_whole_number(question):
    """Ask until the answer is a whole number, and return it."""
    answer = input(question)
    while not answer.isdecimal():
        print("Please type a whole number.")
        answer = input(question)
    return int(answer)


adults = ask_whole_number("Adults: ")
children = ask_whole_number("Children: ")
print("Seats:", adults + children)
