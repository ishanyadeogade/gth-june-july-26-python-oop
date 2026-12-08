
"""
WAP to create class name as MaxFinder with a following functions 
  def setValue(self,list): this function accept list as parameter with 5 values 
  def  getMax(self): this function can find the max value from the list and return it.

"""

class MaxFinder:
    def setValue(self,list):
        self.list=list
    def getMax(self):
        max=self.list[0]
        for ele in self.list:
            if max<ele:
                max=ele
        return max
    
maxFinder = MaxFinder()
maxFinder.setValue([10,5,100,20,30,40])
print(maxFinder.getMax())

"""
100
"""

