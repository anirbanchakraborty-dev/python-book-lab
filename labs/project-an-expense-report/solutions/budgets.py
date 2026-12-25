import sys
from decimal import Decimal
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from expense_report import add_by, category_of, read_expenses  # noqa: E402

BUDGETS = {"food": Decimal("90"), "home": Decimal("90"), "books": Decimal("25")}

expenses, _ = read_expenses(sys.argv[1])
spent = add_by(expenses, category_of)

for name in sorted(BUDGETS.keys() | spent.keys()):
    amount = spent.get(name, Decimal("0"))
    if name not in BUDGETS:
        print(f"{name:<8}{amount:>8.2f}  no budget")
        continue
    left = BUDGETS[name] - amount
    verdict = f"{left:.2f} left" if left >= 0 else f"{-left:.2f} too much"
    print(f"{name:<8}{amount:>8.2f}  {verdict}")
