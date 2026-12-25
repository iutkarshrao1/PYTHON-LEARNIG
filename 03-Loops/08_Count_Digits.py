# Program to count digits in a number

num = int(input("Enter a number: "))

# Use absolute value to handle negative numbers
num = abs(num)

# Initialize digit counter
count = 0

# Handle zero separately
if num == 0:
    count = 1

else:
    # Count digits using division
    while num > 0:
        num = num // 10
        count = count + 1

# Display result
print("Total Digits =", count)