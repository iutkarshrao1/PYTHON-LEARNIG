# Create Car class
class Car:

    # Method to display car details
    def details(self, brand, color):
        print("Brand:", brand)
        print("Color:", color)


# Create objects
car1 = Car()
car2 = Car()

# Display details
car1.details("BMW", "Black")

print()

car2.details("Toyota", "White")