# Create first class
class Dog:

    def sound(self):
        print("Dog barks")


# Create second class
class Cat:

    def sound(self):
        print("Cat meows")


# Create objects
dog = Dog()
cat = Cat()

# Same method name, different behavior
for animal in (dog, cat):
    animal.sound()