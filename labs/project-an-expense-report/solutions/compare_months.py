import sys
from decimal import Decimal
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from expense_report import add_by, category_of, month_of, read_expenses  # noqa: E402

name, first, second = sys.argv[1:]
expenses, _ = read_expenses(name)
before = add_by([one for one in expenses if month_of(one) == first], category_of)
after = add_by([one for one in expenses if month_of(one) == second], category_of)

print(f"{'':<8}{first:>9}{second:>9}{'change':>9}")
for category in sorted(before.keys() | after.keys()):
    old = before.get(category, Decimal("0"))
    new = after.get(category, Decimal("0"))
    print(f"{category:<8}{old:>9.2f}{new:>9.2f}{new - old:>+9.2f}")
