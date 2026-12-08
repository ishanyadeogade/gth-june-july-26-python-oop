
"""
 WAP to  create class name as Factorial with two functions 

  def setValue(self): this function accept number as input from keyboard 
 def  showFactorial(): this function can accept numbers and calculate factorial and display it.

"""

class Factorial :
    def setValue(self):
        self.no= int(input("Enter a number : "))
    def showFactorial(self):
        self.fact=1
        while self.no>1:
            self.fact=self.fact*self.no
            self.no-=1
        return self.fact
        
factorial = Factorial()
factorial.setValue()
print(factorial.showFactorial())

"""

Enter a number : 5
120

"""

        