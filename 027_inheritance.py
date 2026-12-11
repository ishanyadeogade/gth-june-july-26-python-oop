"""
We want to create Calculator using an Inheritance and Calculator contain 4 basic operation like as Add, Mul,Div,Sub

"""

class Value:
    def set_values(self,a,b):
        self.a=a
        self.b=b
    
class Add(Value):
    def add(self):
        print(self.a+self.b)
        
class Sub(Value):
    def sub(self):
        print(self.a-self.b)
        
class Mul(Value):
    def mul(self):
        print(self.a*self.b)
        
class Div(Value):
    def div(self):
        print(self.a/self.b)
        
a = Add()
a.set_values(10,5)
a.add()

s = Sub()
s.set_values(10,5)
s.sub()

m = Mul()
m.set_values(10,5)
m.mul()

d = Div()
d.set_values(10,5)
d.div()

"""
15
5
50
2.0
"""




