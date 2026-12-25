# Program to check basic loan eligibility

# Accept applicant details
age = int(input("Enter your age: "))
salary = float(input("Enter monthly salary: "))

# Check eligibility conditions
if age < 0 or salary < 0:
    print("Invalid input")

elif age >= 21 and salary >= 25000:
    print("You may be eligible for a loan")

else:
    print("You are not eligible based on these conditions")