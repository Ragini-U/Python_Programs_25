from datetime import datetime

x=datetime.now()
print("Current date and time:",x)
print("Today is:",x.strftime("%A"))
print("Today is:",x.strftime("%a"))
print("Month is:",x.strftime("%B"))
print("Month is:",x.strftime("%b"))

print(x.strftime("Today is %A, %B %d, %Y"))
