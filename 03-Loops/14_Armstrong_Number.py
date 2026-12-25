# Program to check Armstrong number

num = int(input("Enter a number: "))

# Store original number
original = num

# Count the number of digits
digits = len(str(abs(num)))

# Initialize sum
total = 0

# Armstrong numbers cannot be negative
if num < 0:
    print("Not an Armstrong Number")

else:
    # Extract digits and calculate powers
    while num > 0:
        digit = num % 10
        total = total + digit ** digits
        num = num // 10

    # Compare sum with original number
    if total == original:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")