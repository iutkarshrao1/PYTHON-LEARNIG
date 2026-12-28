# Creating a custom exception

class InvalidAgeError(Exception):
    pass


try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("You must be 18 or above.")

    print("Registration successful.")

except InvalidAgeError as error:
    print("Error:", error)

except ValueError:
    print("Please enter a valid age.")