import calendar

y=int(input("Enter year: "))
if calendar.isleap(y):
  print(f"{y} is a leap year")
else: 
  print(f"{y} is not a leap year")
