from datetime import datetime
from zoneinfo import ZoneInfo

paris = ZoneInfo("Europe/Paris")
kolkata = ZoneInfo("Asia/Kolkata")

for month in [1, 7]:
    meeting = datetime(2026, month, 15, 10, 0, tzinfo=paris)
    print(meeting, "is", meeting.astimezone(kolkata))
