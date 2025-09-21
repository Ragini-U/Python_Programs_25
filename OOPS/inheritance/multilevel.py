class A:
    def function_A(self):
        print("Inside Function A")

class B(A):
    def function_B(self):
        print("Inside Function B")

class C(B):
    def function_C(self):
        print("Inside Function C")

obj=C()
obj.function_A()
obj.function_B()
obj.function_C()