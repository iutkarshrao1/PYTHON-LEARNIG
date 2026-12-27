# Create a class
class Calculator:

    # Static method
    @staticmethod
    def add(a, b):
        return a + b


# Call static method using class name
result = Calculator.add(10, 20)

# Display result
print("Addition:", result)