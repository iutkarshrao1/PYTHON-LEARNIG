# Program to find the largest of two numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Compare both numbers
if a > b:
    print("Largest Number:", a)

elif b > a:
    print("Largest Number:", b)

else:
    print("Both numbers are equal")