# Define a function
def largest(a, b):

    # Compare both numbers
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Both numbers are equal"

# Take input
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Display result
print("Largest:", largest(num1, num2))