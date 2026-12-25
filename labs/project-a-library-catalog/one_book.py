from datetime import date

from models import Book, Loan, Member, Status

anna = Member("M1", "Anna Berg")
harbor = Book("B1", "The Harbor", "Mei Lin")
print(harbor)

harbor.loan = Loan(anna, date(2027, 3, 22))
harbor.status = Status.LENT
print(harbor.title, "is", harbor.status.value)
print(harbor.loan.member.name)
print(harbor.loan.due)
