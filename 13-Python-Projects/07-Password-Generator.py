
import random
import string

def generate_password(length):
    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password

print("===== PASSWORD GENERATOR =====")

try:
    length = int(input("Enter Password Length: "))

    if length < 8:
        print("Password should be at least 8 characters!")

    else:
        password = generate_password(length)
        print("Generated Password:", password)

except ValueError:
    print("Enter a valid number!")
