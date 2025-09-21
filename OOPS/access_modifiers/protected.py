class Employee:
    def __init__(self,name,company,salary):
        self._Name=name
        self._Company=company
        self._Salary=salary
    def _display_employee(self):
        print("COMPANY :", self._Company)
        print("SALARY  :", self._Salary)

class Myclass(Employee):
    def __init__(self,name,company,salary):
        Employee.__init__(self,name,company,salary)

    def display_data(self):
        print("******EMPLOYEE DETAILS******")
        print("NAME    :", self._Name)
        self._display_employee()

obj=Myclass("Ammu","HCL",25000)
obj.display_data()