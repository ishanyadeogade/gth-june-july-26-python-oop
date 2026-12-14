from typing import final

@final
class Mul:
    def __init__(self,a,b):
        self.__a=a
        self.__b=b

    def get_mul(self):
        return self.__a+self.__b

m = Mul(10,20)
m = Mul(5,4)
result=m.get_mul()
print(result)

"""
9
"""


