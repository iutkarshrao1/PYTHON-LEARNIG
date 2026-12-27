# Take a string from the user
text = input("Enter a string: ")

# Remove all whitespace characters
new_text = "".join(text.split())

# Display result
print("String without spaces:", new_text)