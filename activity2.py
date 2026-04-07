from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass
class Dog(Animal):
    def move(self):
        print("Dogs can walk and run but don't stand unless trained.")
class Human(Animal):
    def move(self):
        print("Humans can walk and run and stand.")
n=Dog()
o=Human()
n.move()
o.move()
