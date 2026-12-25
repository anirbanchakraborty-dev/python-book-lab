def try_it(answer):
    """Show which lines run when a text is turned into a number."""
    print(f"Trying {answer}")
    try:
        number = int(answer)
        print("  the number is", number)
    except ValueError:
        print("  that is not a number")
    print("  after the try")


try_it("12")
try_it("twelve")
