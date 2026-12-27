# Define addition
def add(a, b):
    return a + b

# Define subtraction
def subtract(a, b):
    return a - b

# Define multiplication
def multiply(a, b):
    return a * b

# Define division
def divide(a, b):
    if b == 0:
        return None
    return a / b

# Display menu
print("----- SIMPLE CALCULATOR -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

# Take choice
choice = int(input("Enter your choice: "))

# Take numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform selected operation
if choice == 1:
    print("Result:", add(num1, num2))

elif choice == 2:
    print("Result:", subtract(num1, num2))

elif choice == 3:
    print("Result:", multiply(num1, num2))

elif choice == 4:
    result = divide(num1, num2)

    if result is None:
        print("Cannot divide by zero.")
    else:
        print("Result:", result)

else:
    print("Invalid choice.")