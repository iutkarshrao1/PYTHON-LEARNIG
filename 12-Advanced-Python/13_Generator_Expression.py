# Creating a generator expression

# Generating squares
squares = (num ** 2 for num in range(1, 6))

# Displaying values one by one
for value in squares:
    print(value)