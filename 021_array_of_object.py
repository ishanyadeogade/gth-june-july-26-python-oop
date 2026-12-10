
class Employee:
    def set_employee(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def show_employee(self):
        print(self.id,self.name,self.sal)
        
emp1 = Employee()
emp1.set_employee(1,"Ajay",30000)

emp2=Employee()
emp2.set_employee(2,"Akshay",40000)

emp3=Employee()
emp3.set_employee(3,"Kajal",50000)

emp_list = [emp1,emp2,emp3]

for emp in emp_list:
    emp.show_employee()
    
    
"""
1 Ajay 30000
2 Akshay 40000
3 Kajal 50000
"""



        