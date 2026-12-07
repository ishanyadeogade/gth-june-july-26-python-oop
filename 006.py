
"""
 WAP to create class name as Table with two functions 
def setValue(self): this function accept input from keyboard 
def showTable(self): this function can display table 

 """

class Table:
    def setValue(self):
        self.no=int(input("Enter a number : "))

    def showTable(self):
        i=1;
        while i<=10:
            print(self.no*i)
            i+=1

table = Table()
table.setValue()
table.showTable()

"""

Enter a number : 3
3
6
9
12
15
18
21
24
27
30

"""

