class Student:
    def __init__(self,name,age,course,place,mobile):
        self.Student_name=name
        self.Age=age
        self.Course_name=course
        self.location=place
        self.contact=mobile
    def student_details(self):
        print("********STUDENT DETAILS********")
        print("Student Name  :",self.Student_name)
        print("Student Age  :",self.Age)
        print("Course Name  :",self.Course_name)
        print("Place  :",self.location)
        print("Contact Number  :",self.contact)
obj1=Student("Ragini",28,"Python","TVM",9897568889)
obj1.student_details()

obj2=Student("Ragi",29,"Django","TVM",9897545489)
obj2.student_details()