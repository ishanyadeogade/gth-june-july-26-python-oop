"""
This is another important use of class method suppose if we pass parameter to object via constructor but without constructor you manage it using classmethod like as constructor 

"""
class Employee:
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
        
    @classmethod
    def set_emp_details(cls,id,name,sal):
        return cls(id,name,sal)  # cls is nothing but class Employee means Employee(1,"ajay",30000)
    
    def show_emp_details(self):
        print(self.id,self.name,self.sal)
    

emp1 = Employee(1,"ajay",30000)
emp1.show_emp_details()
#instead of above we can use class method here which will return 'Employee(1,"ajay",30000)'

emp2= Employee.set_emp_details(1,"akshay",40000)
emp2.show_emp_details()

"""

1 ajay 30000
1 akshay 40000

"""


