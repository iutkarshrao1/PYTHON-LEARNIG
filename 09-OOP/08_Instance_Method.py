# Create a class
class Calculator:

    # Instance method
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b


# Create object
calc = Calculator()

# Call methods
print("Addition:", calc.add(10, 20))
print("Multiplication:", calc.multiply(10, 20))