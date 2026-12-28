# Validating email using regular expressions
import re

email = input("Enter your email: ")

# Basic email format pattern
pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

# Checking email format
if re.fullmatch(pattern, email):
    print("Valid email format")
else:
    print("Invalid email format")