# Create a class
class Student:

    def __init__(self, marks):
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):

        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")


# Create object
student = Student(80)

# Get marks
print("Old marks:", student.get_marks())

# Update marks
student.set_marks(95)

# Display updated marks
print("New marks:", student.get_marks())