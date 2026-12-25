# Program to calculate factorial of a number

num = int(input("Enter a number: "))

# Factorial is not defined for negative integers
if num < 0:
    print("Factorial is not defined for negative numbers")

else:
    # Initialize factorial
    fact = 1

    # Multiply numbers from 1 to N
    for i in range(1, num + 1):
        fact = fact * i

    # Display result
    print("Factorial =", fact)