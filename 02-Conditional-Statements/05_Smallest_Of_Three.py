# Program to find the smallest of three numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Compare all three numbers
if a <= b and a <= c:
    print("Smallest Number:", a)

elif b <= a and b <= c:
    print("Smallest Number:", b)

else:
    print("Smallest Number:", c)