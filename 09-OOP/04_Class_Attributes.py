# Create a class
class Student:

    # Class attribute shared by all objects
    college = "PICA"

    def display(self, name):
        print("Name:", name)
        print("College:", Student.college)


# Create objects
student1 = Student()
student2 = Student()

# Display information
student1.display("Utkarsh")
student2.display("Rahul")