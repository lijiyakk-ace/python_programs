from datetime import date, timedelta

today = date.today()
one_day = timedelta(days=1)

print("Yesterday: ", today-one_day)
print("Today: ", today)
print("Tomorrow: ", today+one_day)
