"""

WAP to create class name as Search with two functions 
def setValue(self,list): this function accept list as parameter 
def search(self,value): this function can search value in list and if value found in list collection return its index otherwise return -1


"""

class Search:
    def setValue(self,list):
        self.list=list
    def search(self,value):
        i=0
        index=-1
        while i<len(self.list):
            if self.list[i]==value:
                index=i
                break
            i+=1
        return index

s = Search()
s.setValue([10,20,45,30,35,40])
result = s.search(45)
if(result!=-1):
    print(result)
else:
    print("value not found")
    
"""
2
"""

                
        
        