# Creating a generator function

def number_generator():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

# Calling generator
numbers = number_generator()

# Displaying generated values
for num in numbers:
    print(num)