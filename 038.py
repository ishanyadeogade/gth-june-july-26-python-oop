
# adapter class

from abc import ABC,abstractmethod

class Value(ABC):

    def set_values(self,num1,num2):
        self.num1=num1
        self.num2=num2

    @abstractmethod
    def get_values(self):
        pass

    @abstractmethod
    def get_result(self):
        pass

class ADP(Value):
    def get_values(self):
        pass
    def get_result(self):
        pass

class Add(ADP):

    def get_result(self):
        return self.num1+self.num2

class Mul(ADP):

    def get_values(self):
        return [self.num1,self.num2]
    def get_result(self):
        return self.num1*self.num2


add = Add()
add.set_values(10,20)
print(add.get_result())


mul = Mul()
mul.set_values(10,20)
print(mul.get_result())
print(mul.get_values())


"""
30
200
[10, 20]
"""
