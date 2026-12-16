
"""
Example: we want to design calculator with two different operations like as Add,Mul
from abc import ABC,abstractmethod

"""

from abc import ABC,abstractmethod

class Value(ABC):

    def set_values(self,num1,num2):
        self.num1=num1
        self.num2=num2

    @abstractmethod
    def get_result(self):
        pass

class Add(Value):

    def get_result(self):
        return self.num1+self.num2

class Mul(Value):

    def get_result(self):
        return self.num1*self.num2


add = Add()
add.set_values(10,20)
print(add.get_result())


mul = Mul()
mul.set_values(10,20)
print(mul.get_result())


"""

30
200
"""
