from datetime import date, timedelta

today = date.today()
for i in range(1,6):
    next_day = today + timedelta(days=i)
    print(next_day)