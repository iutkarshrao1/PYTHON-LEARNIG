# Import abstract class tools
from abc import ABC, abstractmethod


# Create abstract class
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


# Child class
class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    # Implement abstract method
    def area(self):
        return self.length * self.breadth


# Create object
rectangle = Rectangle(10, 5)

# Display area
print("Rectangle area:", rectangle.area())