# Program to divide two numbers

# Accept two numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Check whether the second number is zero
if b != 0:

    # Perform division
    result = a / b

    # Display the result
    print("Division =", result)

else:
    # Display error message
    print("Cannot divide by zero")