import re

pwd=input("Enter your password")
pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%*&?!_-])[A-Za-z\d@#$%*&?!_-]{8,}$'

if re.match(pattern,pwd):
    print("valid password")
else:
    print("invalid password")