import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from expense_report import read_expenses  # noqa: E402

expenses, _ = read_expenses(sys.argv[1])
for expense in sorted(expenses, key=lambda one: one["amount"], reverse=True)[:3]:
    print(f"{expense['date']}  {expense['category']:<8}{expense['amount']:>7}")
