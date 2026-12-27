# Parent class
class Person:

    def __init__(self, name):
        self.name = name


# Child class
class Student(Person):

    def __init__(self, name, course):

        # Call parent constructor
        super().__init__(name)

        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)


# Create object
student = Student("Utkarsh", "BCA Hons AIML")

# Display details
student.display()