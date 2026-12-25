# Program to reverse a number

num = int(input("Enter a number: "))

# Store sign separately
sign = -1 if num < 0 else 1
num = abs(num)

# Initialize reversed number
reverse = 0

# Extract digits and build reversed number
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

# Restore original sign
reverse = reverse * sign

# Display result
print("Reversed Number =", reverse)