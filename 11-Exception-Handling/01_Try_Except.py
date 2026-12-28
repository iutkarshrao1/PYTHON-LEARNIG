# Basic try-except example

try:
    # Taking input from user
    num = int(input("Enter a number: "))

    # Displaying the number
    print("Your number is:", num)

except ValueError:
    # Runs if input is not a valid integer
    print("Please enter a valid number.")