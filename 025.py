
"""

WAP to create class name as Employee with following function 
def set_name(self,name): this function can accept name of employee and name should be empty or null 
def set_id(self,id): this function can accept id of employee and id should be greater than 0
def set_sal(self,sal): this function can accept salary of employee  and salary should be greater than 0
def get_name(self): this function can return name of employee
def get_id(self): this function can return id of employee
def get_sal(self): this function can return salary of employee 
Note: declare name,id and salary as private variables 



"""

class Employee: 
    def set_id(self,id):
        if id<1:
            print("invalid id")
        else:
            self.__id=id
    def get_id(self):
        return self.__id;
    def set_name(self,name):
        if name=="":
            print("Invalid name")
        else :
            self.__name=name
    def get_name(self):
        return self.__name
    def set_sal(self,sal):
        if sal<1:
            print("invalid salary")
        else:
            self.__sal=sal
    def get_sal(self):
        return self.__sal
        
emp1 = Employee()
emp1.set_id(1)
emp1.set_name("Ishanya")
emp1.set_sal(-40000)

print(emp1.get_id(),emp1.get_name(),emp1.get_sal())

"""
1 Ishanya 40000
"""

    
    
