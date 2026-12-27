# Create Student class
class Student:

    # Method to display student details
    def display(self, name, age, course):
        print("Name:", name)
        print("Age:", age)
        print("Course:", course)


# Create object
student1 = Student()

# Call method
student1.display("Utkarsh", 19, "BCA Hons AIML")