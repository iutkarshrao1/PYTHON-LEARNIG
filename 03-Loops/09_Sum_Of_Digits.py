# Program to calculate sum of digits

num = int(input("Enter a number: "))

# Handle negative numbers
num = abs(num)

# Initialize sum
total = 0

# Extract and add each digit
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

# Display result
print("Sum of Digits =", total)