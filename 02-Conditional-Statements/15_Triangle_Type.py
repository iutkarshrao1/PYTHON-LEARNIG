# Program to identify the type of triangle

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# First check whether triangle is valid
if a > 0 and b > 0 and c > 0:
    if a + b > c and a + c > b and b + c > a:

        # Check the type of triangle
        if a == b == c:
            print("Equilateral Triangle")

        elif a == b or b == c or a == c:
            print("Isosceles Triangle")

        else:
            print("Scalene Triangle")

    else:
        print("Invalid Triangle")
else:
    print("Invalid side length")