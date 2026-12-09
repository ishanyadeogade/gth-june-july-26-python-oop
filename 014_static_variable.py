
# static variable in python

class Employee:
    company="GSoft Solutions"
    def set_employee(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
        
e1 = Employee()
e1.set_employee(1,"Ajay",40000)
e2 = Employee()
e2.set_employee(2,"Akshay",30000)
    
print(e1.company,e1.id,e1.name,e1.sal)
print(e1.company,e2.id,e2.name,e2.sal)

"""
GSoft Solutions 1 Ajay 40000
GSoft Solutions 2 Akshay 30000
"""

    