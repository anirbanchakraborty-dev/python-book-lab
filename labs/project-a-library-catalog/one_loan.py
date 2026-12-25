from datetime import date

from errors import NotAvailable
from library import Library
from models import Book, Member

library = Library()
library.add_book(Book("B1", "The Harbor", "Mei Lin"))
library.add_member(Member("M1", "Anna Berg"))
library.add_member(Member("M2", "Omar Haddad"))

loan = library.lend("B1", "M1", date(2027, 3, 1))
print(loan.member.name, loan.due)

try:
    library.lend("B1", "M2", date(2027, 3, 4))
except NotAvailable as error:
    print("Refused:", error)

print(len(library.overdue(date(2027, 3, 22))))
print(len(library.overdue(date(2027, 3, 23))))

library.take_back("B1")
print(library.lend("B1", "M2", date(2027, 3, 24)).due)
