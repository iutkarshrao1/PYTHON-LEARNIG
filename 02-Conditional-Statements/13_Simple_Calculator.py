# Program to create a simple calculator

# Accept two numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Accept operator
operator = input("Enter operator (+, -, *, /): ")

# Perform calculation based on operator
if operator == "+":
    print("Addition =", a + b)

elif operator == "-":
    print("Subtraction =", a - b)

elif operator == "*":
    print("Multiplication =", a * b)

elif operator == "/":
    if b != 0:
        print("Division =", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operator")