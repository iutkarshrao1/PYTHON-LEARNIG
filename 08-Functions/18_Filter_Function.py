# Create a list
numbers = [10, 15, 20, 25, 30, 35, 40]

# Define a function to check even numbers
def is_even(number):
    return number % 2 == 0

# Filter even numbers
result = list(filter(is_even, numbers))

# Display result
print("Original list:", numbers)
print("Even numbers:", result)