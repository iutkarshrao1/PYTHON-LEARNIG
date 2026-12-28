# Creating a safe division function

def divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero."


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Calling the function
print("Result:", divide(num1, num2))