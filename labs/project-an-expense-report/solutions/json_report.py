import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from expense_report import add_by, category_of, month_of, read_expenses  # noqa: E402


def as_text(totals):
    """Return the totals in order of name, each amount as text."""
    return {name: str(amount) for name, amount in sorted(totals.items())}


expenses, problems = read_expenses(sys.argv[1])
result = {
    "categories": as_text(add_by(expenses, category_of)),
    "months": as_text(add_by(expenses, month_of)),
    "left_out": problems,
}
print(json.dumps(result, indent=2, ensure_ascii=False))
