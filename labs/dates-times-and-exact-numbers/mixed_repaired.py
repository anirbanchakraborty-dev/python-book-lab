from datetime import datetime, timedelta, timezone

summer = timezone(timedelta(hours=2))
closing = datetime(2027, 6, 19, 18, 0, tzinfo=summer)
posted = datetime(2027, 6, 19, 16, 30, tzinfo=timezone.utc)
print("In time:", posted < closing)
print("Posted at", posted.astimezone(summer))
