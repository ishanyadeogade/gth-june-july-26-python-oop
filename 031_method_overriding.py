from typing import final
# method overriding

class Parent:
    def edu_plan(self):
        print("My Child should be doctor")

    @final
    def property_dist(self,total):
        self.pro_dist=total/2

class Ajay(Parent):
    def edu_plan(self):
        print("I wish to be Engineer")

class Vijay(Parent):
    def property_dist(self,total):
        self.my_dist=total/2+total*10/100


aju = Ajay()
aju.edu_plan();

viju = Vijay()
viju.edu_plan()



