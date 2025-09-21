class A:
    def functionA(self):
        print("Inside Parent Class A")

class B:
    def functionB(self):
        print("Inside Parent Class B")

class C(A,B):
    def functionC(self):
        print("Inside Child Class C")

obj=C()
obj.functionA()
obj.functionB()
obj.functionC()