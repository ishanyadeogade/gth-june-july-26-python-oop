
class User:
    def __init__(self,name,email,contact):
        self.name=name
        self.email=email
        self.contact=contact
        
class Admin(User):
    def __init__(self,name,email,contact):
        super().__init__(name,email,contact)  # constructor chaining using super() constructor 
        print(self.name,self.email,self.contact)
        
class Customer(User):
    def __init__(self,name,email,contact):
        User.__init__(self,name,email,contact) # constructor chaining using class name
        print(self.name,self.email,self.contact)
        
a = Admin("Ishanya","ishanyadeogade@gmail.com",9765331344)
c = Customer("Ajay","ajay@gmail.com",5544332211)

"""

Ishanya ishanyadeogade@gmail.com 9765331344
Ajay ajay@gmail.com 5544332211

"""



