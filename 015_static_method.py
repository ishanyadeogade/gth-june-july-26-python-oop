
# static method in python

class Calculator:
    @staticmethod
    def add(num1,num2):
        print(num1+num2)
    @staticmethod  
    def mul(num1,num2):
        print(num1*num2)
       
Calculator.add(3,4)

c = Calculator()
c.mul(3,4)       
 
"""
 7
12

"""
 
