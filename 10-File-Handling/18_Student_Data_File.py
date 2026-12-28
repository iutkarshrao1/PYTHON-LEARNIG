# Take student details
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course: ")

# Open file in append mode
file = open("student_data.txt", "a")

# Store student details
file.write("Name: " + name + "\n")
file.write("Roll Number: " + roll_no + "\n")
file.write("Course: " + course + "\n")
file.write("--------------------\n")

# Close file
file.close()

print("Student information saved successfully.")