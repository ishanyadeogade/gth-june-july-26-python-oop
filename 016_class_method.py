
# class method in python

class Employee:
    company="Gsoft Solutions"
    
    @classmethod
    def display(cls):
        print(cls)
        print(cls.company)  # cls is Employee class means cls.company is equivalent to Employee.company
        
Employee.display()

"""
<class '__main__.Employee'>
Gsoft Solutions
"""
