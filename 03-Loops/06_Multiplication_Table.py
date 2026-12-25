# Program to print multiplication table

# Accept a number
num = int(input("Enter a number: "))

# Repeat from 1 to 10
for i in range(1, 11):

    # Calculate multiplication
    result = num * i

    # Display table
    print(num, "x", i, "=", result)