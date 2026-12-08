"""
WAP to create class name as CalSquare with two functions 
 
  def setValue(self,n): this function is used for accept number as parameter 
  def calSquare(self): this function is used for calculate square and return it 


"""

class CalSquare:
    def setValue(self,n): # n is local variable here or method level variable can't access outside this method
        self.n=n                 # self.n is instance variable can access anywhere
    def calSquare(self):
        return self.n*self.n
    
cal = CalSquare()
cal.setValue(int(input("Enter a number : ")))
print(cal.calSquare())
        
"""

Enter a number : 4
16

"""
