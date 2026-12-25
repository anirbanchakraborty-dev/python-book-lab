from datetime import datetime, timezone

closing = datetime(2027, 6, 19, 18, 0)
posted = datetime(2027, 6, 19, 16, 30, tzinfo=timezone.utc)
print("In time:", posted < closing)
