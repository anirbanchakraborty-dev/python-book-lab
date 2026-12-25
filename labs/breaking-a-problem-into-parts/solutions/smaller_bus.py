"""Plans the same trip with a smaller bus that costs 106."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from tables import show  # noqa: E402
from trip import rows, trip  # noqa: E402

trip(students=26, adults=4, seats=14, bus_price=106, ticket_price=5)
show(["Part", "What goes in", "What comes out"], rows)
