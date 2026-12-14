
"""

Example: suppose consider we want to design the Simple Calculate and we have three classes name as Value is parent class which contain two methods name as setValue(a,b) and getResult() method which return 0 from Value class and two child classes name as Add and Mul and we have to override getResult() method from Value class in Add and Mul class so getResult() return addition logic from Add class  and getResult() return multiplication logic from Mul class
So you have to perform dynamic polymorphism using above concept 


"""

class Value:
    def set_value(self,a,b):
        self.a=a;
        self.b=b;
    def get_result(self):
        pass

class Add(Value):
    def get_result(self):
        return self.a+self.b

class Mul(Value):
    def get_result(self):
        return self.a*self.b 


v = Value()
v= Mul()
v.set_value(10,20)
print(v.get_result())

v=Add()
v.set_value(20,30)
print(v.get_result())

"""

200
50

"""