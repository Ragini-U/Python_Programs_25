class DemoClass:
    def __init__(self):
        self.Name=""
        self.Age=""
        self.Course=""
        self.Mobile=""
    def person_data(self):
        print("Please enter following details..")
        self.Name = input("Enter Name:")
        self.Age = int(input("Enter Age:"))
        self.Course = input("Enter Course Name:")
        self.Mobile = int(input("Enter mobile number:"))
    def display_details(self):
        print("*********Details********")
        print("Name  :",self.Name)
        print("Age  :",self.Age)
        print("Course  :",self.Course)
        print("Mobile  :",self.Mobile)

obj1=DemoClass()
obj2=DemoClass()

obj1.person_data()
obj2.person_data()

obj1.display_details()
obj2.display_details()