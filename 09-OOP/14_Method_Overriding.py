# Parent class
class Animal:

    def sound(self):
        print("Animal makes a sound")


# Child class
class Dog(Animal):

    # Override parent method
    def sound(self):
        print("Dog barks")


# Create objects
animal = Animal()
dog = Dog()

# Call methods
animal.sound()
dog.sound()