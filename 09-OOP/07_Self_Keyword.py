# Create a class
class Student:

    def __init__(self, name):
        # self refers to the current object
        self.name = name

    def display(self):
        print("Student name:", self.name)


# Create object
student1 = Student("Utkarsh")

# Call method
student1.display()