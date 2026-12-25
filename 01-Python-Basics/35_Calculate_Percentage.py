# Program to calculate percentage

# Accept total marks and obtained marks
total_marks = float(input("Enter total marks: "))
obtained_marks = float(input("Enter obtained marks: "))

# Check total marks to avoid division by zero
if total_marks > 0:

    # Formula: Percentage = (Obtained / Total) * 100
    percentage = (obtained_marks / total_marks) * 100

    # Display percentage
    print("Percentage =", percentage, "%")

else:
    # Display error message
    print("Total marks must be greater than zero")