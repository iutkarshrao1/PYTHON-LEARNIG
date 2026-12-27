# Take a string from the user
text = input("Enter a string: ")

# Check whether the string is not empty
if len(text) > 0:

    # Display first character
    print("First character:", text[0])

    # Display last character
    print("Last character:", text[-1])

else:
    print("String is empty.")