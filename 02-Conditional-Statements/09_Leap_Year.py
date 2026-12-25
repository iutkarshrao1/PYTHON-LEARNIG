# Program to check whether a year is a leap year

year = int(input("Enter a year: "))

# A leap year is divisible by 400,
# or divisible by 4 but not divisible by 100
if year <= 0:
    print("Invalid year")

elif year % 400 == 0:
    print("Leap Year")

elif year % 100 == 0:
    print("Not a Leap Year")

elif year % 4 == 0:
    print("Leap Year")

else:
    print("Not a Leap Year")