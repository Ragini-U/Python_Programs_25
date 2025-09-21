class Company:
    def __init__(self):
        self.Com_name=""
        self.Location=""
        self.Mobile=""
    def company_data(self):
        print("Enter Company Details......")
        self.Com_name = input("Enter Company Name")
        self.Location = input("Enter Company Location")
        self.Mobile = int(input("Enter Company Contact Number"))
    def display_company(self):
        print("_____COMPANY DETAILS_____")
        print("Company Name  :",self.Com_name)
        print("Company Location  :",self.Location)
        print("Company Contact  :",self.Mobile)

class Department(Company):
    def __init__(self):
        super().__init__()
        self.dept_id=""
        self.dept_name=""
        self.manager_name=""
    def dept_data(self):
        self.company_data()
        print("Enter Department Details......")
        self.dept_id = int(input("Enter Department ID"))
        self.dept_name = input("Enter Department Name")
        self.manager_name = input("Enter Manager Name")
    def display_dept(self):
        print("_____DEPARTMENT DETAILS_____")
        print("Department ID  :", self.dept_id)
        print("Department Name  :", self.dept_name)
        print("Manager Name  :", self.manager_name)
        self.display_company()

class Employee(Department):
    def __init__(self):
        super().__init__()
        self.id=""
        self.name=""
        self.designation=""
        self.salary=""
        self.contact=""
    def employee_data(self):
        self.dept_data()
        print("Enter Employee Details......")
        self.id = int(input("Enter Employee ID"))
        self.name = input("Enter Employee Name")
        self.designation = input("Enter Employee Designation")
        self.salary = int(input("Enter Employee Salary"))
        self.contact = int(input("Enter Employee Contact No"))
    def display_employee(self):
        print("_____EMPLOYEE DETAILS_____")
        print("Employee ID  :", self.id)
        print("Employee Name   :", self.name)
        print("Employee Designation   :", self.designation)
        print("Employee Contact  :", self.contact)
        print("Employee Salary  :", self.salary)
        self.display_dept()

emp=Employee()
emp.employee_data()
emp.display_employee()