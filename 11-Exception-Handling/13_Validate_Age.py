# Validating age using exception handling

try:
    age = int(input("Enter your age: "))

    if age < 0 or age > 120:
        raise ValueError("Please enter a valid age.")

    print("Your age is:", age)

except ValueError as error:
    print("Error:", error)