from datetime import datetime

date1=input("Enter first date in YYYY-MM-DD format")
date2=input("Enter second date in YYYY-MM-DD format")

d1= datetime.strptime(date1, "%Y-%m-%d").date()
d2= datetime.strptime(date2, "%Y-%m-%d").date()

diff=d1-d2
print("There are",abs(diff.days),"days in between")