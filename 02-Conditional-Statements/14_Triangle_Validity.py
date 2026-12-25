# Program to check whether a triangle is valid

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# Check the triangle condition
if a > 0 and b > 0 and c > 0:
    if a + b > c and a + c > b and b + c > a:
        print("Valid Triangle")
    else:
        print("Invalid Triangle")
else:
    print("Sides must be positive")