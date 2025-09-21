class College:
    def __init__(self):
        self.College_name=""
        self.Location=""
        self.Contact=""
        self.Address=""
        self.Pin=""
    def college_data(self):
        print("Enter College Details")
        self.College_name = input("Enter College Name")
        self.Location = input("Enter College Location")
        self.Contact = int(input("Enter College Contact"))
        self.Address = input("Enter College Address")
        self.Pin = int(input("Enter College PIN"))
    def display_college(self):
        print("******COLLEGE DETAILS*******")
        print("College Name  :",self.College_name)
        print("College Location  :",self.Location)
        print("College Contact  :",self.Contact)
        print("College Address  :",self.Address)
        print("College PIN  :",self.Pin)

class Dept(College):
    def __init__(self):
        self.dept_id=""
        self.dept_name=""
        self.hod=""
    def dept_data(self):
        print("Enter Department Details")
        self.dept_id = int(input("Enter Dept ID"))
        self.dept_name = input("Enter Dept Name")
        self.hod = input("Enter HOD Name")
    def display_dept(self):
        print("******DEPARTMENT DETAILS*******")
        print("Dept ID  :",self.dept_id)
        print("Dept Name  :",self.dept_name)
        print("HOD Name  :",self.hod)

class Student(Dept):
    def __init__(self):
        self.Student_id=""
        self.Student_name=""
        self.Age=""
        self.Place=""
        self.Course=""
        self.Mobile=""
        self.Mailid=""
    def student_data(self):
        print("Enter Student Details")
        self.Student_id = int(input("Enter Student ID"))
        self.Student_name = input("Enter Student Name")
        self.Age = int(input("Enter Student Age"))
        self.Place = input("Enter Student Place")
        self.Course = input("Enter Course Name")
        self.Mobile = int(input("Enter Student Mobile"))
        self.Mailid = input("Enter Student Mail")
    def display_student(self):
        print("********STUDENT DETAILS********")
        print("Student ID  :",self.Student_id)
        print("Student Name  :",self.Student_name)
        print("Student Age  :",self.Age)
        print("Course Name  :",self.Course)
        print("Student Location  :",self.Place)
        print("Student Mobile  :",self.Mobile)
        print("Student Mail  :",self.Mailid)

obj=Student()
obj.college_data()
obj.dept_data()
obj.student_data()

obj.display_college()
obj.display_dept()
obj.display_student()
