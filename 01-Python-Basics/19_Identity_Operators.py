# Program to demonstrate identity operators

a = [1, 2, 3]

# b refers to the same list as a
b = a

# c is a separate list with the same values
c = [1, 2, 3]

# is checks whether two variables refer to the same object
print("a is b:", a is b)
print("a is c:", a is c)

# is not checks whether they are different objects
print("a is not c:", a is not c)