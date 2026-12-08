
"""

 WAP to Create class name as Factorial with a two functions 
def setValue(self,no): this function is used for accept number as parameter 
def getFactorial(self): this function is used for calculate factorial and return its result

"""

class Factorial:
    def setValue(self,no):
        self.no=no
    def getFactorial(self):
        fact=1
        while self.no>1:
            fact=fact*self.no
            self.no-=1
        return fact
    
fact = Factorial()
fact.setValue(int(input("Enter a value : ")))
print(fact.getFactorial())

"""

Enter a value : 4
24

"""
