# Create a class
class Student:

    def __init__(self, name, age):

        # Instance attributes
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Create objects with different values
student1 = Student("Utkarsh", 19)
student2 = Student("Rahul", 20)

# Display details
student1.display()

print()

student2.display()