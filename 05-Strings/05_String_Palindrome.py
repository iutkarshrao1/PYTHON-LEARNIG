# Take a string from the user
text = input("Enter a string: ")

# Convert to lowercase and remove spaces
clean_text = text.replace(" ", "").lower()

# Reverse the string
reverse = clean_text[::-1]

# Compare original and reversed strings
if clean_text == reverse:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")