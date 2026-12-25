from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

paris = ZoneInfo("Europe/Paris")
evening = datetime(2026, 3, 28, 20, 0, tzinfo=paris)
next_evening = evening + timedelta(days=1)
print(evening)
print(next_evening)

passed = next_evening.astimezone(timezone.utc) - evening.astimezone(timezone.utc)
print("Hours that passed:", passed.total_seconds() / 3600)
