# Create a list
numbers = [1, 2, 3, 4, 5]

# Create a function to calculate square
def square(number):
    return number * number

# Apply function to every list element
result = list(map(square, numbers))

# Display result
print("Original list:", numbers)
print("Squared list:", result)