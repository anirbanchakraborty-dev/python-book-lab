"""Shows how the dot turns a function into a method."""


class Account:
    def __init__(self, owner):
        self.owner = owner

    def greet(self, word):
        return f"{word}, {self.owner}"


anna = Account("Anna")
in_class = vars(Account)["greet"]
print("in the class:", type(in_class).__name__)
print("after the dot:", type(anna.greet).__name__)
print("it keeps the object:", anna.greet.__self__ is anna)
print("it keeps the function:", anna.greet.__func__ is in_class)
print(anna.greet("Hello"))
print(in_class.__get__(anna)("Hello"))
print(Account.greet(anna, "Hello"))
