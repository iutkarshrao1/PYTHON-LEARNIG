
import json
import os

FILE = "students.json"

def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_students():
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)

def add_student():
    roll = input("Enter Roll Number: ")
    if any(s["roll"] == roll for s in students):
        print("Roll number already exists!")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students.append({
        "roll": roll,
        "name": name,
        "age": age,
        "course": course
    })
    save_students()
    print("Student added successfully!")

def view_students():
    for s in students:
        print(s)

def search_student():
    roll = input("Enter Roll Number: ")
    for s in students:
        if s["roll"] == roll:
            print(s)
            return
    print("Student not found!")

def update_student():
    roll = input("Enter Roll Number: ")
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("New Name: ")
            s["age"] = input("New Age: ")
            s["course"] = input("New Course: ")
            save_students()
            print("Updated successfully!")
            return
    print("Student not found!")

def delete_student():
    roll = input("Enter Roll Number: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            save_students()
            print("Deleted successfully!")
            return
    print("Student not found!")

students = load_students()

while True:
    print("\n--- STUDENT MANAGEMENT ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        break
    else:
        print("Invalid choice!")
