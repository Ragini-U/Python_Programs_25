from datetime import datetime,date

class Person:
    def __init__(self):
        self.name=""
        self.country=""
        self.dob=""
    def input_details(self):
        self.name=input("Enter your Name:")
        self.country=input("Enter your Country:")
        self.dob=input("Enter your Date of birth(yyyy-mm-dd):")
    def calculate_age(self):
        date1 = datetime.strptime(self.dob, "%Y-%m-%d").date()
        today_date=date.today()
        diff=today_date.year-date1.year
        print("Age:",diff)
    def display_details(self):
        print("Name:",self.name)
        print("Country:",self.country)
        print("DOB:",self.dob)

obj1=Person()
obj1.input_details()
obj1.display_details()
obj1.calculate_age()
