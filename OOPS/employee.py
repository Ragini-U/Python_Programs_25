class Employee:
    def __init__(self,id,name,age,place,company,salary):
        self.emp_id = id
        self.emp_name = name
        self.emp_age = age
        self.location = place
        self.company_name = company
        self.Salary = salary
    def employee_details(self):
        print("********STUDENT DETAILS********")
        print("Employee Id  :", self.emp_id)
        print("Employee Name  :", self.emp_name)
        print("Employee Age  :", self.emp_age)
        print("Location  :", self.location)
        print("Company Name  :", self.company_name)
        print("Employee Salary  :", self.Salary)

obj1=Employee(101,"Neenu",22,"EKM","TCS","25000")
obj1.employee_details()

obj2=Employee(id=101,age=22,place="EKM",company="TCS",name="Niya",salary="25000")
obj2.employee_details()