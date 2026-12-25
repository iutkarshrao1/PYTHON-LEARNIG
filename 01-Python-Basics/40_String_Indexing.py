# Program to access characters using indexing

# Accept a string
text = input("Enter a string: ")

# Check whether the string has at least two characters
if len(text) >= 2:

    # Access first character
    print("First Character:", text[0])

    # Access second character
    print("Second Character:", text[1])

    # Access last character using negative indexing
    print("Last Character:", text[-1])

else:
    # Display message if string is too short
    print("Please enter at least two characters")