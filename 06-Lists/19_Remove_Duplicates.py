# Create a list with duplicate values
numbers = [10, 20, 10, 30, 20, 40, 30]

# Create an empty list
unique_numbers = []

# Check every number
for number in numbers:

    # Add only if it is not already present
    if number not in unique_numbers:
        unique_numbers.append(number)

# Display result
print("Original list:", numbers)
print("Without duplicates:", unique_numbers)