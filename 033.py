
from typing import final

class Parent:
    @final
    def display(self):
        print("final method from Parent class")

class Child(Parent):

    def display(self):
        print("final method overrided in Child class from Parent class ")

c = Child()
c.display()

"""
final method overrided in Child class from Parent class

we expected runtime error that method is final and at runtime it will give an error.

we can use mypy

python -m pip install mypy

mypy 033.py
033.py:11: error: Cannot override final attribute "display" (previously declared in base class "Parent")  [misc]

"""
