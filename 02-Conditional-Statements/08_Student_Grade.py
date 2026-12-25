# Program to calculate student grade

marks = float(input("Enter your marks: "))

# Check marks and assign grades
if marks < 0 or marks > 100:
    print("Invalid Marks")

elif marks >= 90:
    print("Grade A+")

elif marks >= 80:
    print("Grade A")

elif marks >= 70:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

elif marks >= 40:
    print("Grade D")

else:
    print("Grade F - Fail")