# Parent class
class Animal:

    def eat(self):
        print("Animal is eating")


# Child class inherits Animal
class Dog(Animal):

    def bark(self):
        print("Dog is barking")


# Create child class object
dog = Dog()

# Call parent method
dog.eat()

# Call child method
dog.bark()