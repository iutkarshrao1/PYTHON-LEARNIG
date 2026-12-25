# Program to check alphabet, digit or special character

ch = input("Enter a character: ")

# Check whether input is one character
if len(ch) != 1:
    print("Please enter only one character")

# Check alphabet
elif ch.isalpha():
    print("Alphabet")

# Check digit
elif ch.isdigit():
    print("Digit")

# Otherwise it is a special character
else:
    print("Special Character")