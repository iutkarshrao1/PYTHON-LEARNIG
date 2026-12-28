# Working with CSV files
import csv

# Creating and writing a CSV file
with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    # Writing headings
    writer.writerow(["Name", "Course", "Marks"])

    # Writing student records
    writer.writerow(["Utkarsh", "BCA", 85])
    writer.writerow(["Rahul", "BCA", 90])
    writer.writerow(["Priya", "BCA", 95])


# Reading CSV file
with open("students.csv", "r") as file:

    reader = csv.reader(file)

    print("Student Records:")

    for row in reader:
        print(row)