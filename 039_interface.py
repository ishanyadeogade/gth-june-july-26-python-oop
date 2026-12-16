
from typing import Protocol

class Animal(Protocol):
    def sound(self)->None:
        ...

class Dog(Animal):
    def sound(self):
        print("Dog is Barking")

class Cat(Animal):
    def sound(self):
        print("Cat makes soulful sound")

dog = Dog()
dog.sound()

cat = Cat()
cat.sound()

"""

Dog is Barking
Cat makes soulful sound

"""
