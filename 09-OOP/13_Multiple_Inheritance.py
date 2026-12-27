# First parent class
class Father:

    def skill1(self):
        print("Father: Driving")


# Second parent class
class Mother:

    def skill2(self):
        print("Mother: Cooking")


# Child class inherits both parents
class Child(Father, Mother):

    def skill3(self):
        print("Child: Programming")


# Create object
child = Child()

# Call all methods
child.skill1()
child.skill2()
child.skill3()