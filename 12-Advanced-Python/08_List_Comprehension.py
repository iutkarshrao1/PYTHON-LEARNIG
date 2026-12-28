# Creating a list using list comprehension

# Normal list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Creating squares of numbers
squares = [num ** 2 for num in numbers]

# Creating even numbers
even = [num for num in numbers if num % 2 == 0]

print("Original list:", numbers)
print("Squares:", squares)
print("Even numbers:", even)