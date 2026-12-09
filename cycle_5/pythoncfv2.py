import datetime
import time

dt = datetime.datetime.now()
info = time.localtime()

print("1.Current date and time: ", dt)
print("2.Current year: ",dt.year)
print("3.Month of the year: ", dt.month)
print("4.Week number of the year: ", dt.isocalendar().week)
print("5.Weekday of the week: ", dt.isocalendar().weekday)
print("6.Day of year: ", info.tm_yday)
print("7.Day of the month: ", dt.day)
print("8.Day of week: ", dt.strftime("%A"))
