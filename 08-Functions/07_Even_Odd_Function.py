# Define a function
def check_number(number):

    # Check even or odd
    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

# Take input
num = int(input("Enter a number: "))

# Call function
check_number(num)