# Program to calculate sum of first N natural numbers

# Accept a number
n = int(input("Enter a number: "))

# Initialize sum
total = 0

# Add numbers from 1 to N
for i in range(1, n + 1):
    total = total + i

# Display result
print("Sum =", total)