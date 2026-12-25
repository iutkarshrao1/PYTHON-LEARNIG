# Program to check whether a number is palindrome

num = int(input("Enter a number: "))

# Store original number
original = num

# Initialize reverse
reverse = 0

# Reverse the number
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

# Compare original and reversed number
if original >= 0 and original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")