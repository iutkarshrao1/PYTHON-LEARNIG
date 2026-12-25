# Program to check whether a student passes or fails

marks = float(input("Enter your marks: "))

# Check the marks
if marks < 0 or marks > 100:
    print("Invalid marks")

elif marks >= 40:
    print("Pass")

else:
    print("Fail")