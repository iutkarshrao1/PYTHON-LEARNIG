# Random number generator
import random

# Taking range from user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

# Checking range
if start <= end:
    number = random.randint(start, end)
    print("Generated number:", number)
else:
    print("Starting number must be smaller.")