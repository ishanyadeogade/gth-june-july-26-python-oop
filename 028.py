"""
 WAP to Create class name as StoreList with a function def setList(self,list)
So this function can store only list data and create different child classes name as 
Sort this class accept list from StoreList class and sort your list data, FindMax this class can accept list using StoreList class and find maximum value from list.

"""

class StoreList:
    def set_list(self,list):
        self.list=list
    
class Sort(StoreList):
    def sort_list(self):
        i=0
        length = len(self.list)
        while i<length:
            j=i+1
            while j<length:
                if self.list[j]<self.list[i]:
                    temp = self.list[i]
                    self.list[i]=self.list[j]
                    self.list[j]=temp
                j+=1
            i+=1
        print(self.list)
        
class FindMax(StoreList):
    def find_max(self):
        max=self.list[0]
        i=1
        length=len(self.list)
        while i<length:
            if self.list[i]>max:
                max=self.list[i]
            i+=1
        print(max)
        
        
list= [10,20,5,3,2,1]
print("Sorting List") 
sort = Sort()
sort.set_list(list)
sort.sort_list()

print("Max Element of List") 
max = FindMax()
max.set_list(list)
max.find_max()

"""
Sorting List
[1, 2, 3, 5, 10, 20]
Max Element of List
20
"""
