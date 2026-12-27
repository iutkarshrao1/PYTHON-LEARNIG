# Define factorial function
def factorial(number):

    # Factorial is not defined for negative integers
    if number < 0:
        return None

    # Start with 1
    result = 1

    # Calculate factorial
    for i in range(1, number + 1):
        result = result * i

    return result

# Take input
num = int(input("Enter a number: "))

# Display result
answer = factorial(num)

if answer is None:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial:", answer)