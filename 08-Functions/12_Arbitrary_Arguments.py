# Define function using *args
def add_numbers(*numbers):

    # Initialize total
    total = 0

    # Add all numbers
    for number in numbers:
        total += number

    return total

# Call function with different numbers of arguments
print("Sum:", add_numbers(10, 20))
print("Sum:", add_numbers(10, 20, 30))
print("Sum:", add_numbers(10, 20, 30, 40))