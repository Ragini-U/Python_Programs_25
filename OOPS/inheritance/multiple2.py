class Person:
    def __init__(self):
        self.Name=""
        self.Age=""
        self.Place=""
        self.Mobile=""
    def person_data(self):
        print("Enter Personal Details......")
        self.Name = input("Enter Person Name")
        self.Age = int(input("Enter Person Age"))
        self.Place = input("Enter Person Place")
        self.Mobile = int(input("Enter Mobile Number"))
    def display_person(self):
        print("*******PERSONAL DETAILS********")
        print("Name  :",self.Name)
        print("Age  :",self.Age)
        print("Place  :",self.Place)
        print("Mobile  :",self.Mobile)

class Company:
    def __init__(self):
        self.C_name=""
        self.Location=""
        self.Contact=""
    def company_data(self):
        print("Enter Company Details......")
        self.C_name = input("Enter Company Name")
        self.Location = input("Enter Company Location")
        self.Contact = int(input("Enter Company Contact"))
    def display_company(self):
        print("*******COMPANY DETAILS********")
        print("Company Name  :", self.C_name)
        print("Company Location  :", self.Location)
        print("Company Contact  :", self.Contact)

class Employee(Person,Company):
    def __init__(self):
        self.Emp_id=""
        self.Designation=""
        self.Salary=""
    def employee_data(self):
        print("Enter Employee Details...")
        self.Emp_id= int(input("Enter Employee ID"))
        self.Designation = input("Enter Designation")
        self.Salary = int(input("Enter Employee Salary"))
    def display_employee(self):
        print("*******EMPLOYEE DETAILS********")
        print("Employee ID  :", self.Emp_id)
        print("Designation  :", self.Designation)
        print("Employee Salary  :", self.Salary)

obj=Employee()
obj.person_data()
obj.company_data()
obj.employee_data()

obj.display_person()
obj.display_company()
obj.display_employee()