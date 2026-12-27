# First parent class
class Grandfather:

    def house(self):
        print("Grandfather owns a house")


# Child of Grandfather
class Father(Grandfather):

    def car(self):
        print("Father owns a car")


# Child of Father
class Son(Father):

    def bike(self):
        print("Son owns a bike")


# Create Son object
son = Son()

# Access methods from all three classes
son.house()
son.car()
son.bike()