# Create a class
class Student:

    # Constructor
    def __init__(self, name, course):

        self.name = name
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)


# Create object
student1 = Student("Utkarsh", "BCA Hons AIML")

# Display details
student1.display()