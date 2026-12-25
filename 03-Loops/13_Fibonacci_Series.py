# Program to print Fibonacci series

n = int(input("Enter number of terms: "))

# First two Fibonacci numbers
a = 0
b = 1

# Check number of terms
if n <= 0:
    print("Enter a positive number")

else:
    # Generate Fibonacci series
    for i in range(n):
        print(a, end=" ")

        # Calculate next number
        c = a + b

        # Update values
        a = b
        b = c
        