# Program to check voting eligibility

age = int(input("Enter your age: "))

# Check whether age is valid and sufficient
if age < 0:
    print("Invalid age")

elif age >= 18:
    print("You are eligible to vote")

else:
    print("You are not eligible to vote")