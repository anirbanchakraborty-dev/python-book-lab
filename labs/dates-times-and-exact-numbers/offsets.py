from datetime import datetime, timedelta, timezone

west = timezone(timedelta(hours=-5))
east = timezone(timedelta(hours=5, minutes=30))

call = datetime(2027, 6, 19, 9, 0, tzinfo=west)
print(call)
print(call.astimezone(timezone.utc))
print(call.astimezone(east))
print(call == call.astimezone(east))
