
from typing import final

@final
class Parent:
    def display(self):
        print("final method from Parent class")

class Child(Parent):

    def display(self):
        print("final method overrided in Child class from Parent class ")

c = Child()
c.display()

"""
 mypy 034.py
034.py:9: error: Cannot inherit from final class "Parent"

"""
