class Student:
    def __init__(self,name,age,place,course):
        self.Name=name
        self.Age=age
        self.Place=place
        self.Course=course
    def display_data(self):
        print("******STUDENT DETAILS******")
        print("Name     :",self.Name)
        print("Age      :",self.Age)
        print("Place    :",self.Place)
        print("Course   :",self.Course)

obj=Student("Nima","20","Kottayam","BCA")
obj.display_data()