class Class1:
    def myfunction(self):
        print("Inside My Function")

class Class2(Class1):
    def newfunction(self):
        print("Inside My Function")

obj1=Class2()
obj1.myfunction()
obj1.newfunction()