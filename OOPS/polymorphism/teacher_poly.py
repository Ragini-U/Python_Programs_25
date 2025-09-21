class Teacher:
    def __init__(self):
        self.teacher_name=""
        self.subject=""
    def function1(self):
        print("Please enter the teacher details...")
        self.teacher_name = input("Enter Teacher Name:")
        self.subject = input("Enter Subject:")
    def display_data(self):
        print("*****TEACHER DETAILS*****")
        print("Teacher Name :",self.teacher_name)
        print("Subject  :",self.subject)

class Student:
    def __init__(self):
        self.stud_name=""
        self.course=""
    def function2(self):
        print("Please enter the student details...")
        self.stud_name = input("Enter Student Name:")
        self.course = input("Enter Subject:")
    def display_data(self):
        print("*****STUDENT DETAILS*****")
        print("Student Name :",self.stud_name)
        print("Course  :",self.course)

obj1=Teacher()
obj1.function1()
obj1.display_data()

obj2=Student()
obj2.function2()
obj2.display_data()