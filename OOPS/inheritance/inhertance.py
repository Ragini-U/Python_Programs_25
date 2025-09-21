class Myclass:
    def function1(self):
        print("Inside function1")
    def function2(self):
        print("Inside function2")

class Newclass(Myclass):
    def newfunction(self):
        print("Inside new function")

obj1=Newclass()
obj1.function1()
obj1.function2()
obj1.newfunction()