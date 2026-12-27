# Take student information
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course: ")
marks = float(input("Enter marks: "))

# Store information in dictionary
student = {
    "name": name,
    "roll_no": roll_no,
    "course": course,
    "marks": marks
}

# Display student details
print("\n----- STUDENT INFORMATION -----")

for key, value in student.items():
    print(key, ":", value)