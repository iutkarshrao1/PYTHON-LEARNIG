# Program to swap two numbers

# Accept two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Display values before swapping
print("Before Swapping:")
print("A =", a)
print("B =", b)

# Swap the values using tuple unpacking
a, b = b, a

# Display values after swapping
print("After Swapping:")
print("A =", a)
print("B =", b)