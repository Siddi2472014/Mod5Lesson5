from abc import ABC, abstractmethod
class AbstractExample(ABC):
    def display(self, x):
        print("The value of x is", self.x)
    @abstractmethod
    def absmethod(self):
        print("This is from parent class.")
class Example(AbstractExample):
    def absmethod(self):
        super().absmethod()
        print("This is from child class.")
n = Example()
n.x = (10)
n.display(n.x)
n.absmethod()
