
class Employee:
    company="Gsoft Solutions"
    def set_emp_details(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def show_emp_details(self,count):
        print(count,self.id,self.name,self.company)
    
e1 = Employee()
e1.set_emp_details(1,"Ajay",30000)
e1.company="google"
e1.show_emp_details(1)

e2 = Employee()
e2.set_emp_details(1,"Akshay",40000)
e2.show_emp_details(2)

"""
1 1 Ajay google
2 1 Akshay Gsoft Solutions
"""




