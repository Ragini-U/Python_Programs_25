class Company:
    def __init__(self):
        self.Company_name=""
        self.Location=""
        self.Email=""
        self.Mobile=""
    def company_data(self):
        print("Enter your company details....")
        self.Company_name =input("Enter Company Name")
        self.Location =input("Enter Company Location")
        self.Email = input("Enter Company Mail")
        self.Mobile = input("Enter Company Contact")
    def display_company(self):
        print("*****COMPANY DETAILS******")
        print("Company Name   :",self.Company_name)
        print("Company Location   :",self.Location)
        print("Company Mail   :",self.Email)
        print("Company Contact   :",self.Mobile)

class Employee(Company):
    def __init__(self):
        self.Emp_name=""
        self.Designation=""
        self.Mail=""
        self.Salary=""
    def employee_data(self):
        print("Enter employee details....")
        self.Emp_name = input("Enter Employee Name")
        self.Designation = input("Enter the Designation")
        self.Mail = input("Enter Employee Mail")
        self.Salary = input("Enter Employee Salary")
    def display_employee(self):
        print("*****COMPANY DETAILS******")
        print("Employee Name   :",self.Emp_name)
        print("Designation   :",self.Designation)
        print("Employee Mail   :",self.Mail)
        print("Employee Salary  :",self.Salary)

obj1=Employee()
obj1.company_data()
obj1.employee_data()
obj1.display_company()
obj1.display_employee()