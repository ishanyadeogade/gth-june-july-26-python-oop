
"""
 WAP to input two values consider first as base , second as index and calculate power using classes and objects 

  def acceptInput(self):  this function can accept input as parameter 
  def calPower(self): this function can calculate power and display it 

"""

class Power:
    def acceptInput(self):
        self.base=int(input("Enter a base : "))
        self.index=int(input("Enter a index : "))
    def calPower(self):
        self.p=1
        i=1
        while i<=self.index:
            self.p=self.p*self.base;
            i+=1
        print(self.p)

power = Power()
power.acceptInput()
power.calPower()

"""

Enter a base : 4
Enter a index : 3
64

"""