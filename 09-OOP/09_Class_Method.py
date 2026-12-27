# Create a class
class Student:

    college = "PICA"

    # Class method
    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college

    @classmethod
    def display(cls):
        print("College:", cls.college)


# Display original college
Student.display()

# Change college
Student.change_college("PICA University")

# Display updated college
Student.display()