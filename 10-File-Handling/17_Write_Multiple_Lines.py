# Open file in write mode
file = open("students.txt", "w")

# Create a list of student names
students = ["Utkarsh", "Rahul", "Amit", "Priya"]

# Write multiple lines
for student in students:
    file.write(student + "\n")

# Close file
file.close()

print("Student names saved successfully.")