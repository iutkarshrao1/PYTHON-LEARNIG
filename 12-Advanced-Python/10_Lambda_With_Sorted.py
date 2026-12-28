# Using lambda with sorted()

students = [
    ("Amit", 75),
    ("Rahul", 90),
    ("Utkarsh", 85),
    ("Ayushi", 95)
]

# Sorting students according to marks
students.sort(key=lambda student: student[1])

print("Students sorted by marks:")

for student in students:
    print(student[0], "-", student[1])