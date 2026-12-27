# Define recursive factorial function
def factorial(number):

    # Base condition
    if number == 0 or number == 1:
        return 1

    # Function calls itself
    return number * factorial(number - 1)

# Take input
num = int(input("Enter a number: "))

# Check valid input
if num < 0:
    print("Enter a non-negative number.")
else:
    print("Factorial:", factorial(num))